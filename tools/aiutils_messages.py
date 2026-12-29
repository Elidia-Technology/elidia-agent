#!/usr/bin/env python3
"""AiUtils messages tool — non-streaming Anthropic-compatible completion.

Wraps the Developer API's ``POST /v1/messages`` (SDK 1.2.0 ``messages``
namespace). Streaming is deliberately not exposed: the tool layer has no
streaming handler, and ``create_stream`` does not populate
``last_dt_consumed`` the way the non-streaming call does.
"""

from __future__ import annotations

import json
import logging

logger = logging.getLogger(__name__)

from tools import aiutils_client
from tools.registry import registry, tool_error

AIUTILS_MESSAGES_SCHEMA = {
    "name": "aiutils_messages",
    "description": (
        "Create a chat completion via the AiUtils Developer API's "
        "Anthropic-compatible Messages endpoint (non-streaming). Returns the "
        "joined text, stop reason, token usage and the DT charged."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "model": {
                "type": "string",
                "description": "Model id, e.g. 'claude-haiku-4-5' or a gateway slug.",
            },
            "max_tokens": {
                "type": "integer",
                "description": "Maximum output tokens (required by the Anthropic shape).",
            },
            "messages": {
                "type": "array",
                "description": (
                    "Anthropic-style messages: [{role, content}]. content is a "
                    "string or a list of content blocks."
                ),
                "items": {
                    "type": "object",
                    "properties": {
                        "role": {"type": "string", "description": "'user' or 'assistant'."},
                        "content": {
                            "description": "A string or a list of content blocks.",
                        },
                    },
                    "required": ["role", "content"],
                },
            },
            "system": {
                "type": "string",
                "description": "Top-level system prompt (optional).",
            },
            "temperature": {
                "type": "number",
                "description": "Sampling temperature (optional).",
            },
            "top_p": {
                "type": "number",
                "description": "Nucleus sampling threshold (optional).",
            },
            "top_k": {
                "type": "integer",
                "description": "Top-k sampling (optional).",
            },
            "stop_sequences": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Sequences that end generation (optional).",
            },
        },
        "required": ["model", "max_tokens", "messages"],
    },
}


def _validate_messages(messages) -> str | None:
    if not isinstance(messages, list) or not messages:
        return "messages must be a non-empty list of {role, content} objects"
    for i, message in enumerate(messages):
        if not isinstance(message, dict):
            return f"message {i} must be an object with role and content"
        if not str(message.get("role") or "").strip():
            return f"message {i} is missing role"
        if message.get("content") is None:
            return f"message {i} is missing content"
    return None


def _handle_messages(args, **kw):
    model = str(args.get("model") or "").strip()
    if not model:
        return tool_error("model is required")

    max_tokens = args.get("max_tokens")
    if not isinstance(max_tokens, int) or isinstance(max_tokens, bool) or max_tokens <= 0:
        return tool_error("max_tokens must be a positive integer")

    messages = args.get("messages")
    err = _validate_messages(messages)
    if err:
        return tool_error(err)

    # Messages bill on token usage and can be priced from the catalog; the
    # guard runs before the call and fails closed.
    guard = aiutils_client.check_spend_allowed(
        model, {"max_tokens": max_tokens, "messages": messages}
    )
    if not guard.get("ok"):
        return tool_error(guard.get("error", "Credit guard failed"))

    optional = {
        "system": args.get("system"),
        "temperature": args.get("temperature"),
        "top_p": args.get("top_p"),
        "top_k": args.get("top_k"),
        "stop_sequences": args.get("stop_sequences"),
    }
    call_kwargs = {k: v for k, v in optional.items() if v is not None}

    try:
        client = guard["client"]
        msg = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            messages=messages,
            **call_kwargs,
        )
    except Exception as exc:
        logger.warning("aiutils_messages failed: %s", exc)
        handled = aiutils_client.handle_sdk_error(exc, action="message generation")
        return tool_error(handled or f"Message generation failed: {exc}")

    try:
        from tools import aiutils_cost_memory

        aiutils_cost_memory.record_from_client(aiutils_cost_memory.model_key(model), client)
    except Exception as exc:  # pragma: no cover - never load-bearing
        logger.debug("Could not record observed message cost for %s: %s", model, exc)

    content_blocks = getattr(msg, "content", None) or []
    text = "\n".join(
        b.get("text", "")
        for b in content_blocks
        if isinstance(b, dict) and b.get("type") == "text"
    )
    return json.dumps(
        {
            "id": getattr(msg, "id", None),
            "model": getattr(msg, "model", model),
            "stop_reason": getattr(msg, "stop_reason", None),
            "content": text,
            "usage": getattr(msg, "usage", {}) or {},
            "dt_consumed": getattr(client, "last_dt_consumed", None),
        },
        ensure_ascii=False,
        default=str,
    )


registry.register(
    name="aiutils_messages",
    toolset="aiutils",
    schema=AIUTILS_MESSAGES_SCHEMA,
    handler=_handle_messages,
    check_fn=aiutils_client.check_aiutils_messages_requirements,
    emoji="💬",
)
