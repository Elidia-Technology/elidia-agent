#!/usr/bin/env python3
"""AiUtils quantum tools — backends, circuits and QUBO annealing.

One action-dispatched tool covering the Developer API quantum surface. There is
no async job to poll: the gateway runs the circuit/anneal inline and returns
``status: "completed"`` with the result in the POST response.

Billing: ``local`` is free; every other backend (``braket``, ``pennylane``,
``ibm``) is paid per shot and is guarded before the call. ``anneal`` runs the
local QAOA engine only, so it is free too.
"""

from __future__ import annotations

import json
import logging

logger = logging.getLogger(__name__)

from tools import aiutils_client
from tools.registry import registry, tool_error

# Mirrors the gateway's gate vocabulary (quantum_routes.py::_GATE_ARITY).
_GATE_ARITY = {"h": 1, "x": 1, "rx": 1, "ry": 1, "rz": 1, "cx": 2, "zz": 2, "measure": 0}
MAX_QUBITS = 24
MAX_SHOTS = 100_000
MAX_QUBO_SIZE = 10

AIUTILS_QUANTUM_SCHEMA = {
    "name": "aiutils_quantum",
    "description": (
        "Run quantum circuits and QUBO annealing on the AiUtils Developer API "
        "quantum surface, and list the available backends. Actions: backends "
        "(unbilled), submit_circuit (local backend is free; paid backends are "
        "billed), get_circuit (unbilled read by job_id), anneal (local QAOA, "
        "free). The result is returned inline — there is no job to poll."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "action": {
                "type": "string",
                "enum": ["backends", "submit_circuit", "get_circuit", "anneal"],
                "description": (
                    "backends: list backends + billing model · "
                    "submit_circuit: run a gate circuit · "
                    "get_circuit: read a submitted job by job_id · "
                    "anneal: solve a QUBO on the local QAOA engine"
                ),
            },
            "backend": {
                "type": "string",
                "description": (
                    "submit_circuit: backend name (default 'local'). "
                    "anneal: must be 'local'."
                ),
            },
            "num_qubits": {
                "type": "integer",
                "description": f"submit_circuit: number of qubits (1-{MAX_QUBITS}).",
            },
            "gates": {
                "type": "array",
                "description": (
                    "submit_circuit: gate list; each gate is "
                    "{type, targets, angle}. Types: h, x, rx, ry, rz, cx, zz, "
                    "measure. cx/zz take 2 targets, measure 0, the rest 1."
                ),
                "items": {"type": "object"},
            },
            "measurements": {
                "type": "array",
                "items": {"type": "integer"},
                "description": "submit_circuit: qubit indices to measure (optional).",
            },
            "shots": {
                "type": "integer",
                "description": (
                    f"submit_circuit: number of shots (1-{MAX_SHOTS}, default 1024)."
                ),
            },
            "seed": {
                "type": "integer",
                "description": "submit_circuit: random seed (default 0).",
            },
            "job_id": {
                "type": "string",
                "description": "get_circuit: the job id returned by submit_circuit.",
            },
            "qubo": {
                "type": "array",
                "items": {"type": "array", "items": {"type": "number"}},
                "description": (
                    "anneal: square QUBO matrix (2x2 up to "
                    f"{MAX_QUBO_SIZE}x{MAX_QUBO_SIZE})."
                ),
            },
            "p": {
                "type": "integer",
                "description": "anneal: QAOA depth (1-4, default 1).",
            },
            "top_k": {
                "type": "integer",
                "description": "anneal: number of solutions to return (1-10, default 1).",
            },
        },
        "required": ["action"],
    },
}


def _format_quantum_error(exc):
    """Render a quantum APIError/ProviderError the shared handler leaves alone.

    ``handle_sdk_error`` covers 402/auth/rate-limit/forbidden and returns None
    for the rest. The gateway puts a structured detail on 422/503 — a dict
    ``{"error", "message", "job_id"}`` — which the SDK carries as the
    exception's first argument. Pull out the human message instead of showing
    the raw dict.
    """
    msg = getattr(exc, "detail", None)
    if msg is None and getattr(exc, "args", None):
        msg = exc.args[0]
    if msg is None:
        msg = str(exc)
    if isinstance(msg, dict):
        msg = msg.get("message") or msg.get("error") or str(msg)
    return f"Quantum request failed ({getattr(exc, 'status_code', 'error')}): {msg}"


def _validate_circuit(num_qubits, gates, shots) -> str | None:
    if not isinstance(num_qubits, int) or isinstance(num_qubits, bool):
        return "num_qubits must be an integer"
    if not (1 <= num_qubits <= MAX_QUBITS):
        return f"num_qubits must be between 1 and {MAX_QUBITS}"
    if not isinstance(shots, int) or isinstance(shots, bool):
        return "shots must be an integer"
    if not (1 <= shots <= MAX_SHOTS):
        return f"shots must be between 1 and {MAX_SHOTS}"
    if not isinstance(gates, list):
        return "gates must be a list of gate objects"
    for i, gate in enumerate(gates):
        if not isinstance(gate, dict):
            return f"gate {i} must be an object like {{'type': 'h', 'targets': [0]}}"
        gtype = str(gate.get("type") or "").strip().lower()
        if gtype not in _GATE_ARITY:
            return f"gate {i}: unknown type {gtype!r}; allowed: {sorted(_GATE_ARITY)}"
        targets = gate.get("targets") or []
        if not isinstance(targets, list) or any(
            not isinstance(t, int) or isinstance(t, bool) for t in targets
        ):
            return f"gate {i} ({gtype}): targets must be a list of qubit indices"
        if any(t < 0 for t in targets):
            return f"gate {i} ({gtype}): targets must be non-negative"
        arity = _GATE_ARITY[gtype]
        if len(targets) != arity:
            return f"gate {i} ({gtype}) requires {arity} target(s), got {len(targets)}"
        if any(t >= num_qubits for t in targets):
            return f"gate {i} ({gtype}): target out of range for {num_qubits} qubits"
    return None


def _validate_anneal(qubo, p, top_k) -> str | None:
    if not isinstance(qubo, list) or not (2 <= len(qubo) <= MAX_QUBO_SIZE):
        return f"qubo must be a square matrix of size 2 to {MAX_QUBO_SIZE}"
    n = len(qubo)
    for row in qubo:
        if not isinstance(row, list) or len(row) != n:
            return "qubo must be square"
        for value in row:
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                return "qubo entries must be numbers"
    if not isinstance(p, int) or isinstance(p, bool) or not (1 <= p <= 4):
        return "p must be an integer between 1 and 4"
    if not isinstance(top_k, int) or isinstance(top_k, bool) or not (1 <= top_k <= 10):
        return "top_k must be an integer between 1 and 10"
    return None


def _record_cost(slug: str, client) -> None:
    """Best-effort: a bookkeeping failure never fails a completed call."""
    try:
        from tools import aiutils_cost_memory

        aiutils_cost_memory.record_from_client(aiutils_cost_memory.tool_key(slug), client)
    except Exception as exc:  # pragma: no cover - never load-bearing
        logger.debug("Could not record observed quantum cost for %s: %s", slug, exc)


def _handle_backends(args, **kw):
    try:
        result = aiutils_client.get_client().quantum.backends()
    except Exception as exc:
        logger.warning("aiutils_quantum backends failed: %s", exc)
        handled = aiutils_client.handle_sdk_error(exc, action="quantum backend listing")
        return tool_error(handled or _format_quantum_error(exc))
    return json.dumps(result, ensure_ascii=False, default=str)


def _handle_submit_circuit(args, **kw):
    backend = str(args.get("backend") or "local").strip().lower() or "local"
    num_qubits = args.get("num_qubits")
    gates = args.get("gates") or []
    shots = args.get("shots") if args.get("shots") is not None else 1024
    seed = args.get("seed") if args.get("seed") is not None else 0
    measurements = args.get("measurements") or []

    err = _validate_circuit(num_qubits, gates, shots)
    if err:
        return tool_error(err)

    # Paid backends: guard BEFORE the call (fail closed) and reuse the guard's
    # client for the submission. Local is free — no wallet round trip.
    if backend != "local":
        guard = aiutils_client.check_spend_allowed(client=None)
        if not guard.get("ok"):
            return tool_error(guard.get("error", "Credit guard failed"))
        client = guard["client"]
    else:
        try:
            client = aiutils_client.get_client()
        except Exception as exc:
            handled = aiutils_client.handle_sdk_error(exc, action="quantum circuit submission")
            return tool_error(handled or _format_quantum_error(exc))

    try:
        result = client.quantum.submit_circuit(
            gates,
            num_qubits,
            backend=backend,
            measurements=measurements,
            shots=shots,
            seed=seed,
        )
    except Exception as exc:
        logger.warning("aiutils_quantum submit_circuit failed: %s", exc)
        handled = aiutils_client.handle_sdk_error(exc, action="quantum circuit submission")
        return tool_error(handled or _format_quantum_error(exc))

    _record_cost(f"quantum-circuit-{backend}", client)
    return json.dumps(result, ensure_ascii=False, default=str)


def _handle_get_circuit(args, **kw):
    job_id = str(args.get("job_id") or "").strip()
    if not job_id:
        return tool_error("job_id is required for action 'get_circuit'")
    try:
        result = aiutils_client.get_client().quantum.get_circuit(job_id)
    except Exception as exc:
        logger.warning("aiutils_quantum get_circuit failed: %s", exc)
        handled = aiutils_client.handle_sdk_error(exc, action="quantum job lookup")
        return tool_error(handled or _format_quantum_error(exc))
    return json.dumps(result, ensure_ascii=False, default=str)


def _handle_anneal(args, **kw):
    backend = str(args.get("backend") or "local").strip().lower() or "local"
    qubo = args.get("qubo")
    p = args.get("p") if args.get("p") is not None else 1
    top_k = args.get("top_k") if args.get("top_k") is not None else 1

    if backend != "local":
        return tool_error(
            "anneal only supports backend 'local' (it runs the local QAOA engine)"
        )
    err = _validate_anneal(qubo, p, top_k)
    if err:
        return tool_error(err)

    try:
        client = aiutils_client.get_client()
        result = client.quantum.anneal(qubo, p=p, top_k=top_k)
    except Exception as exc:
        logger.warning("aiutils_quantum anneal failed: %s", exc)
        handled = aiutils_client.handle_sdk_error(exc, action="quantum annealing")
        return tool_error(handled or _format_quantum_error(exc))

    _record_cost("quantum-anneal", client)
    return json.dumps(result, ensure_ascii=False, default=str)


def handle_aiutils_quantum(args, **kw):
    action = str(args.get("action") or "").strip().lower()
    logger.debug(f"Entered into handle_aiutils_quantum: action={action}")
    dispatch = {
        "backends": _handle_backends,
        "submit_circuit": _handle_submit_circuit,
        "get_circuit": _handle_get_circuit,
        "anneal": _handle_anneal,
    }
    handler = dispatch.get(action)
    if handler is None:
        return tool_error(
            f"unknown action {action!r}. Valid: backends, submit_circuit, get_circuit, anneal"
        )
    return handler(args, **kw)


registry.register(
    name="aiutils_quantum",
    toolset="aiutils",
    schema=AIUTILS_QUANTUM_SCHEMA,
    handler=handle_aiutils_quantum,
    check_fn=aiutils_client.check_aiutils_quantum_requirements,
    emoji="⚛️",
)
