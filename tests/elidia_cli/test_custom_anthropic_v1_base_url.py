"""Regression tests: a custom Anthropic-compatible endpoint configured with an
OpenAI-style ``/v1`` base_url must not produce ``/v1/v1/messages``.

The Anthropic SDK appends its own ``/v1/messages`` to ``base_url``.  Users who
add an Anthropic-compatible gateway the OpenAI way — ``https://host/v1`` — got
``https://host/v1/v1/messages`` and a 404.  Only the built-in providers
(opencode-zen/go, azure-foundry, native anthropic, the Entra bearer path)
stripped the trailing ``/v1``; the custom-provider runtime path never did.

Fix (two layers):
  1. ``elidia_cli.runtime_provider._strip_v1_for_anthropic_messages`` applied at
     every runtime-resolution site that can return ``anthropic_messages``.
  2. ``agent.anthropic_adapter.build_anthropic_client`` strips it as well, so
     any caller that builds an Anthropic client is covered regardless of which
     resolver produced the base_url.

``_detect_api_mode_for_url`` also now recognises ``api.anthropic.com`` as
``anthropic_messages`` (it previously fell through to ``chat_completions`` for
custom entries pointing at the native endpoint).
"""

from __future__ import annotations

import json
from unittest.mock import patch

import pytest

from elidia_cli import runtime_provider as rp
from elidia_cli.runtime_provider import (
    _detect_api_mode_for_url,
    _resolve_named_custom_runtime,
    _strip_v1_for_anthropic_messages,
)


# ---------------------------------------------------------------------------
# Helper
# ---------------------------------------------------------------------------


class TestStripV1Helper:
    def test_anthropic_transport_strips_trailing_v1(self):
        assert (
            _strip_v1_for_anthropic_messages("https://gw.example/v1", "anthropic_messages")
            == "https://gw.example"
        )

    def test_anthropic_transport_strips_v1_with_trailing_slash(self):
        assert (
            _strip_v1_for_anthropic_messages("https://gw.example/v1/", "anthropic_messages")
            == "https://gw.example"
        )

    def test_anthropic_transport_keeps_path_prefix(self):
        assert (
            _strip_v1_for_anthropic_messages(
                "https://gw.example/anthropic/v1", "anthropic_messages"
            )
            == "https://gw.example/anthropic"
        )

    def test_openai_transport_keeps_v1(self):
        assert (
            _strip_v1_for_anthropic_messages("https://gw.example/v1", "chat_completions")
            == "https://gw.example/v1"
        )

    def test_only_a_trailing_v1_is_stripped(self):
        # v10 / v11 are different API versions and must survive untouched.
        assert (
            _strip_v1_for_anthropic_messages("https://gw.example/v10", "anthropic_messages")
            == "https://gw.example/v10"
        )

    def test_empty_base_url_is_safe(self):
        assert _strip_v1_for_anthropic_messages("", "anthropic_messages") == ""
        assert _strip_v1_for_anthropic_messages(None, "anthropic_messages") == ""


# ---------------------------------------------------------------------------
# api_mode detection: native Anthropic endpoint
# ---------------------------------------------------------------------------


class TestNativeAnthropicDetection:
    def test_api_anthropic_com_is_anthropic_messages(self):
        assert _detect_api_mode_for_url("https://api.anthropic.com") == "anthropic_messages"

    def test_api_anthropic_com_with_v1_is_anthropic_messages(self):
        assert _detect_api_mode_for_url("https://api.anthropic.com/v1") == "anthropic_messages"

    def test_lookalike_host_is_not_anthropic(self):
        assert _detect_api_mode_for_url("https://api.anthropic.com.example/v1") is None


# ---------------------------------------------------------------------------
# Runtime resolution
# ---------------------------------------------------------------------------


def _config_with_provider(**entry):
    return {
        "_config_version": 12,
        "providers": {"gw": {"name": "gw", "api_key": "test-key-not-real", **entry}},
    }


@pytest.fixture
def no_credential_pool(monkeypatch):
    monkeypatch.setattr(rp, "_try_resolve_from_custom_pool", lambda *a, **k: None)


def _resolve(monkeypatch, config, provider="gw", **kwargs):
    monkeypatch.setattr(rp, "load_config", lambda: config)
    return _resolve_named_custom_runtime(requested_provider=provider, **kwargs)


def test_named_custom_anthropic_provider_strips_v1(monkeypatch, no_credential_pool):
    config = _config_with_provider(
        api="https://gw.example/v1", transport="anthropic_messages", default_model="claude-x"
    )
    runtime = _resolve(monkeypatch, config)

    assert runtime is not None
    assert runtime["api_mode"] == "anthropic_messages"
    assert runtime["base_url"] == "https://gw.example"
    assert runtime["model"] == "claude-x"


def test_named_custom_openai_provider_keeps_v1(monkeypatch, no_credential_pool):
    config = _config_with_provider(
        api="https://gw.example/v1", transport="chat_completions", default_model="gpt-x"
    )
    runtime = _resolve(monkeypatch, config)

    assert runtime is not None
    assert runtime["api_mode"] == "chat_completions"
    assert runtime["base_url"] == "https://gw.example/v1"


def test_named_custom_provider_auto_detects_native_anthropic_and_strips_v1(
    monkeypatch, no_credential_pool
):
    """No explicit transport: the URL alone must select anthropic_messages AND
    strip the /v1 the user typed."""
    config = _config_with_provider(api="https://api.anthropic.com/v1", default_model="claude-x")
    runtime = _resolve(monkeypatch, config)

    assert runtime is not None
    assert runtime["api_mode"] == "anthropic_messages"
    assert runtime["base_url"] == "https://api.anthropic.com"


def test_direct_alias_anthropic_url_strips_v1(monkeypatch, no_credential_pool):
    """provider=custom + explicit base_url (model_aliases path)."""
    monkeypatch.setattr(rp, "load_config", lambda: {"_config_version": 12})
    runtime = _resolve_named_custom_runtime(
        requested_provider="custom",
        explicit_base_url="https://api.anthropic.com/v1",
        explicit_api_key="test-key-not-real",
    )

    assert runtime is not None
    assert runtime["api_mode"] == "anthropic_messages"
    assert runtime["base_url"] == "https://api.anthropic.com"


def test_explicit_runtime_anthropic_base_url_strips_v1():
    """``--base-url https://gw/v1`` with provider=anthropic (explicit path)."""
    runtime = rp._resolve_explicit_runtime(
        provider="anthropic",
        requested_provider="anthropic",
        model_cfg={"provider": "anthropic"},
        explicit_base_url="https://gw.example/v1",
        explicit_api_key="test-key-not-real",
    )

    assert runtime is not None
    assert runtime["api_mode"] == "anthropic_messages"
    assert runtime["base_url"] == "https://gw.example"


def test_azure_anthropic_explicit_base_url_strips_v1(monkeypatch):
    """Azure Anthropic short-circuit with a /v1-suffixed endpoint."""
    monkeypatch.setenv("AZURE_ANTHROPIC_KEY", "test-key-not-real")

    runtime = rp.resolve_runtime_provider(
        requested="anthropic",
        explicit_base_url="https://my-res.services.ai.azure.com/anthropic/v1",
    )

    assert runtime["source"] == "azure-explicit"
    assert runtime["api_mode"] == "anthropic_messages"
    assert runtime["base_url"] == "https://my-res.services.ai.azure.com/anthropic"


def test_api_key_provider_config_base_url_strips_v1(monkeypatch):
    """model.base_url for a registry api-key provider (e.g. the MiniMax China
    endpoint) is honoured as-is upstream — the /v1 must come off for
    anthropic_messages."""
    monkeypatch.setattr(
        rp,
        "resolve_api_key_provider_credentials",
        lambda provider: {
            "base_url": "https://api.minimaxi.com/anthropic/v1",
            "api_key": "test-key-not-real",
            "source": "env",
        },
    )
    monkeypatch.setattr(
        rp,
        "load_config",
        lambda: {
            "_config_version": 12,
            "model": {
                "provider": "minimax",
                "api_mode": "anthropic_messages",
                "base_url": "https://api.minimaxi.com/anthropic/v1",
                "default": "minimax-m2",
            },
        },
    )
    monkeypatch.setattr(rp, "load_pool", lambda provider: None)

    runtime = rp.resolve_runtime_provider(requested="minimax")

    assert runtime["provider"] == "minimax"
    assert runtime["api_mode"] == "anthropic_messages"
    assert runtime["base_url"] == "https://api.minimaxi.com/anthropic"


def _native_anthropic_model(monkeypatch, oauth_token="test-key-not-real", **model):
    monkeypatch.setattr(
        "agent.anthropic_adapter.resolve_anthropic_token", lambda: oauth_token
    )
    monkeypatch.setattr(
        rp,
        "load_config",
        lambda: {
            "_config_version": 12,
            "model": {"provider": "anthropic", "default": "claude-x", **model},
        },
    )
    monkeypatch.setattr(rp, "load_pool", lambda provider: None)


def test_native_anthropic_honours_anthropic_base_url_env(monkeypatch):
    """ANTHROPIC_BASE_URL is the anthropic provider's declared base-URL env var
    (elidia_cli/auth.py ProviderConfig.base_url_env_var) and the var the
    official Anthropic SDK honours — it must reach the wire, /v1 stripped."""
    monkeypatch.setenv("ANTHROPIC_BASE_URL", "https://gw.example/anthropic/v1")
    _native_anthropic_model(monkeypatch)

    runtime = rp.resolve_runtime_provider(requested="anthropic")

    assert runtime["provider"] == "anthropic"
    assert runtime["api_mode"] == "anthropic_messages"
    assert runtime["base_url"] == "https://gw.example/anthropic"


def test_native_anthropic_config_base_url_wins_over_env(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_BASE_URL", "https://env.example/v1")
    _native_anthropic_model(monkeypatch, base_url="https://cfg.example/v1")

    runtime = rp.resolve_runtime_provider(requested="anthropic")

    assert runtime["base_url"] == "https://cfg.example"


def test_native_anthropic_defaults_to_api_anthropic_com(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_BASE_URL", raising=False)
    _native_anthropic_model(monkeypatch)

    runtime = rp.resolve_runtime_provider(requested="anthropic")

    assert runtime["base_url"] == "https://api.anthropic.com"


def test_native_anthropic_custom_endpoint_prefers_api_key_over_oauth(monkeypatch):
    """A gateway configured by env must get its own ANTHROPIC_API_KEY — not a
    Claude Code OAuth token that resolve_anthropic_token() prefers (priority 3)
    and that the gateway rejects with 401."""
    monkeypatch.setenv("ANTHROPIC_BASE_URL", "https://gw.example/anthropic")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "gw-key-not-real")
    _native_anthropic_model(monkeypatch, oauth_token="sk-ant-oat01-claude-code")

    runtime = rp.resolve_runtime_provider(requested="anthropic")

    assert runtime["base_url"] == "https://gw.example/anthropic"
    assert runtime["api_key"] == "gw-key-not-real"


def test_native_anthropic_default_endpoint_keeps_oauth_priority(monkeypatch):
    """With the stock endpoint the historical OAuth-first priority is unchanged."""
    monkeypatch.delenv("ANTHROPIC_BASE_URL", raising=False)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "gw-key-not-real")
    _native_anthropic_model(monkeypatch, oauth_token="sk-ant-oat01-claude-code")

    runtime = rp.resolve_runtime_provider(requested="anthropic")

    assert runtime["api_key"] == "sk-ant-oat01-claude-code"


# ---------------------------------------------------------------------------
# Adapter: the client actually built must not double the /v1
# ---------------------------------------------------------------------------


class TestAnthropicClientBaseUrl:
    def test_build_anthropic_client_strips_trailing_v1(self):
        from agent.anthropic_adapter import build_anthropic_client

        with patch("agent.anthropic_adapter._anthropic_sdk") as mock_sdk:
            build_anthropic_client("test-key-not-real", base_url="https://gw.example/v1")
            kwargs = mock_sdk.Anthropic.call_args[1]
            assert kwargs["base_url"] == "https://gw.example"

    def test_build_anthropic_client_leaves_other_paths_alone(self):
        from agent.anthropic_adapter import build_anthropic_client

        with patch("agent.anthropic_adapter._anthropic_sdk") as mock_sdk:
            build_anthropic_client("test-key-not-real", base_url="https://gw.example/anthropic")
            kwargs = mock_sdk.Anthropic.call_args[1]
            assert kwargs["base_url"] == "https://gw.example/anthropic"

    def test_real_client_sends_messages_to_v1_messages(self):
        """End-to-end: the request URL the SDK actually builds ends in
        ``/v1/messages`` exactly once, with no ``/v1/v1`` doubling."""
        pytest.importorskip("anthropic")
        httpx = pytest.importorskip("httpx")

        from agent.anthropic_adapter import build_anthropic_client

        seen = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen["path"] = request.url.path
            seen["host"] = request.url.host
            body = {
                "id": "msg_test",
                "type": "message",
                "role": "assistant",
                "model": "claude-x",
                "content": [{"type": "text", "text": "ok"}],
                "stop_reason": "end_turn",
                "stop_sequence": None,
                "usage": {"input_tokens": 1, "output_tokens": 1},
            }
            return httpx.Response(
                200,
                content=json.dumps(body).encode(),
                headers={"content-type": "application/json"},
            )

        transport = httpx.MockTransport(handler)
        client = build_anthropic_client(
            "test-key-not-real", base_url="https://gw.example/v1"
        )
        # Swap in the mock transport on the client the builder produced.
        client._client = httpx.Client(
            transport=transport, base_url=client.base_url
        )
        client.messages.create(
            model="claude-x",
            max_tokens=16,
            messages=[{"role": "user", "content": "hi"}],
        )

        assert seen["host"] == "gw.example"
        assert seen["path"] == "/v1/messages"
