"""Tests for the AiUtils quantum tool (aiutils_quantum).

Handlers are exercised directly with a fake AiUtils client injected through
``aiutils_client``; no network or real SDK is involved. The central guarantee
under test: a billed (non-local) circuit is never submitted when the credit
guard refuses.
"""

import json
import sys
import types

import pytest

from tools import aiutils_client, aiutils_quantum


class _FakeQuantum:
    def __init__(self):
        self.backends_called = False
        self.submit_calls = []
        self.get_calls = []
        self.anneal_calls = []

    def backends(self):
        self.backends_called = True
        return {"backends": [{"name": "local", "is_available": True}], "count": 1}

    def submit_circuit(
        self, gates, num_qubits, backend="local", measurements=None, shots=1024, seed=0
    ):
        self.submit_calls.append(
            {
                "gates": gates,
                "num_qubits": num_qubits,
                "backend": backend,
                "measurements": measurements,
                "shots": shots,
                "seed": seed,
            }
        )
        return {
            "job_id": "j1",
            "status": "completed",
            "backend": backend,
            "dt_reserved": 0,
            "dt_consumed": 0,
            "result": {"counts": {"0": 512}},
        }

    def get_circuit(self, job_id):
        self.get_calls.append(job_id)
        return {"id": job_id, "status": "completed"}

    def anneal(self, qubo, backend="local", p=1, top_k=1):
        self.anneal_calls.append(
            {"qubo": qubo, "backend": backend, "p": p, "top_k": top_k}
        )
        return {
            "job_id": "a1",
            "status": "completed",
            "backend": "local",
            "dt_reserved": 0,
            "dt_consumed": 0,
            "result": {"solutions": []},
        }


class _FakeWallet:
    def __init__(self, balance_dt=100):
        self.balance_dt = balance_dt
        self.balance_calls = 0
        self.estimate_calls = []

    def estimate_cost(self, model, parameters=None):
        self.estimate_calls.append((model, parameters))
        return types.SimpleNamespace(estimated_dt=7)

    def balance(self):
        self.balance_calls += 1
        return types.SimpleNamespace(balance_dt=self.balance_dt)


class _FakeClient:
    def __init__(self, balance_dt=100):
        self.quantum = _FakeQuantum()
        self.wallet = _FakeWallet(balance_dt)
        self.last_dt_consumed = None


@pytest.fixture
def fake_client(monkeypatch):
    fake = _FakeClient()
    monkeypatch.setattr(
        aiutils_client, "get_client", lambda *a, **k: fake
    )
    return fake


@pytest.fixture
def cost_calls(monkeypatch):
    calls = []
    from tools import aiutils_cost_memory

    monkeypatch.setattr(
        aiutils_cost_memory,
        "record_from_client",
        lambda key, client: calls.append(key),
    )
    return calls


def _parse(result):
    return json.loads(result)


class TestAiUtilsQuantum:
    def test_backends_returns_list_and_makes_no_wallet_read(self, fake_client, cost_calls):
        result = _parse(aiutils_quantum.handle_aiutils_quantum({"action": "backends"}))
        assert result["count"] == 1
        assert fake_client.quantum.backends_called is True
        assert fake_client.wallet.balance_calls == 0
        assert fake_client.wallet.estimate_calls == []

    def test_submit_circuit_local_no_guard(self, monkeypatch, fake_client, cost_calls):
        guard_calls = []
        monkeypatch.setattr(
            aiutils_client,
            "check_spend_allowed",
            lambda *a, **k: guard_calls.append((a, k)) or {"ok": True},
        )
        result = _parse(
            aiutils_quantum.handle_aiutils_quantum(
                {
                    "action": "submit_circuit",
                    "num_qubits": 1,
                    "gates": [{"type": "h", "targets": [0]}],
                    "backend": "local",
                    "shots": 512,
                    "seed": 7,
                }
            )
        )
        assert result["status"] == "completed"
        assert guard_calls == []
        assert fake_client.quantum.submit_calls == [
            {
                "gates": [{"type": "h", "targets": [0]}],
                "num_qubits": 1,
                "backend": "local",
                "measurements": [],
                "shots": 512,
                "seed": 7,
            }
        ]
        assert cost_calls == ["tool:quantum-circuit-local"]

    def test_submit_circuit_paid_guard_refuses_means_no_call(
        self, monkeypatch, fake_client, cost_calls
    ):
        monkeypatch.setattr(
            aiutils_client,
            "check_spend_allowed",
            lambda *a, **k: {"ok": False, "error": "Insufficient DT balance"},
        )
        result = _parse(
            aiutils_quantum.handle_aiutils_quantum(
                {
                    "action": "submit_circuit",
                    "num_qubits": 1,
                    "gates": [{"type": "h", "targets": [0]}],
                    "backend": "braket",
                }
            )
        )
        assert "Insufficient DT balance" in result["error"]
        assert fake_client.quantum.submit_calls == []
        assert cost_calls == []

    def test_submit_circuit_paid_with_funded_guard_proceeds(
        self, monkeypatch, fake_client, cost_calls
    ):
        monkeypatch.setattr(
            aiutils_client,
            "check_spend_allowed",
            lambda *a, **k: {"ok": True, "client": fake_client},
        )
        result = _parse(
            aiutils_quantum.handle_aiutils_quantum(
                {
                    "action": "submit_circuit",
                    "num_qubits": 1,
                    "gates": [{"type": "h", "targets": [0]}],
                    "backend": "braket",
                    "shots": 100,
                }
            )
        )
        assert result["status"] == "completed"
        assert fake_client.quantum.submit_calls[0]["backend"] == "braket"
        assert fake_client.quantum.submit_calls[0]["shots"] == 100
        assert cost_calls == ["tool:quantum-circuit-braket"]

    def test_anneal_local_no_guard(self, monkeypatch, fake_client, cost_calls):
        guard_calls = []
        monkeypatch.setattr(
            aiutils_client,
            "check_spend_allowed",
            lambda *a, **k: guard_calls.append(1) or {"ok": True},
        )
        result = _parse(
            aiutils_quantum.handle_aiutils_quantum(
                {
                    "action": "anneal",
                    "qubo": [[0, -1], [-1, 0]],
                    "p": 2,
                    "top_k": 3,
                }
            )
        )
        assert result["status"] == "completed"
        assert guard_calls == []
        assert fake_client.quantum.anneal_calls == [
            {
                "qubo": [[0, -1], [-1, 0]],
                "backend": "local",
                "p": 2,
                "top_k": 3,
            }
        ]
        assert cost_calls == ["tool:quantum-anneal"]

    def test_get_circuit_by_job_id_no_guard(self, monkeypatch, fake_client, cost_calls):
        guard_calls = []
        monkeypatch.setattr(
            aiutils_client,
            "check_spend_allowed",
            lambda *a, **k: guard_calls.append(1) or {"ok": True},
        )
        result = _parse(
            aiutils_quantum.handle_aiutils_quantum(
                {"action": "get_circuit", "job_id": "j1"}
            )
        )
        assert result["id"] == "j1"
        assert fake_client.quantum.get_calls == ["j1"]
        assert guard_calls == []

    def test_unknown_action_names_valid_actions(self):
        result = _parse(
            aiutils_quantum.handle_aiutils_quantum({"action": "nope"})
        )
        assert "unknown action" in result["error"]
        for valid in ("backends", "submit_circuit", "get_circuit", "anneal"):
            assert valid in result["error"]

    def test_requirements_false_when_quantum_namespace_missing(self, monkeypatch):
        monkeypatch.setattr(aiutils_client, "api_key", lambda: "test-key")
        monkeypatch.setitem(sys.modules, "aiutils_sdk.quantum", None)
        assert aiutils_client.check_aiutils_quantum_requirements() is False

    def test_requirements_false_without_api_key(self, monkeypatch):
        monkeypatch.setattr(aiutils_client, "api_key", lambda: None)
        assert aiutils_client.check_aiutils_quantum_requirements() is False

    def test_requirements_true_when_available(self, monkeypatch):
        monkeypatch.setattr(aiutils_client, "api_key", lambda: "test-key")
        assert aiutils_client.check_aiutils_quantum_requirements() is True
