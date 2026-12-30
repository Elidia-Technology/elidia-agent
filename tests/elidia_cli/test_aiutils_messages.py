"""Tests for the AiUtils messages tool (aiutils_messages).

Handlers are exercised directly with a fake AiUtils client injected through
``aiutils_client``; no network or real SDK is involved. The central guarantee
under test: a billed message call is never made when the credit guard refuses.
"""

import json
import sys
import types

import pytest

from tools import aiutils_client, aiutils_messages


class _FakeMessages:
    def __init__(self, result):
        self.result = result
        self.calls = []

    def create(self, model, max_tokens, messages, **kwargs):
        self.calls.append(
            {
                "model": model,
                "max_tokens": max_tokens,
                "messages": messages,
                **kwargs,
            }
        )
        return self.result


class _FakeWallet:
    def estimate_cost(self, model, parameters=None):
        return types.SimpleNamespace(estimated_dt=7)

    def balance(self):
        return types.SimpleNamespace(balance_dt=100)


class _FakeClient:
    def __init__(self, message=None):
        self.messages = _FakeMessages(
            message
            or types.SimpleNamespace(
                id="msg_1",
                model="m",
                stop_reason="end_turn",
                content=[
                    {"type": "text", "text": "hello"},
                    {"type": "text", "text": "world"},
                ],
                usage={"input_tokens": 5, "output_tokens": 2},
            )
        )
        self.wallet = _FakeWallet()
        self.last_dt_consumed = 0


@pytest.fixture
def fake_client(monkeypatch):
    fake = _FakeClient()
    monkeypatch.setattr(aiutils_client, "get_client", lambda *a, **k: fake)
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


class TestAiUtilsMessages:
    def test_missing_model(self):
        result = _parse(
            aiutils_messages._handle_messages(
                {
                    "max_tokens": 10,
                    "messages": [{"role": "user", "content": "hi"}],
                }
            )
        )
        assert "model is required" in result["error"]

    def test_missing_max_tokens(self):
        result = _parse(
            aiutils_messages._handle_messages(
                {
                    "model": "m",
                    "messages": [{"role": "user", "content": "hi"}],
                }
            )
        )
        assert "max_tokens" in result["error"]

    def test_missing_messages(self):
        result = _parse(
            aiutils_messages._handle_messages(
                {"model": "m", "max_tokens": 10}
            )
        )
        assert "messages" in result["error"]

    def test_guard_refusal_means_no_call(self, monkeypatch, fake_client, cost_calls):
        monkeypatch.setattr(
            aiutils_client,
            "check_spend_allowed",
            lambda *a, **k: {"ok": False, "error": "Insufficient DT balance"},
        )
        result = _parse(
            aiutils_messages._handle_messages(
                {
                    "model": "m",
                    "max_tokens": 10,
                    "messages": [{"role": "user", "content": "hi"}],
                }
            )
        )
        assert "Insufficient DT balance" in result["error"]
        assert fake_client.messages.calls == []
        assert cost_calls == []

    def test_success_returns_joined_text_and_usage(
        self, monkeypatch, fake_client, cost_calls
    ):
        monkeypatch.setattr(
            aiutils_client,
            "check_spend_allowed",
            lambda *a, **k: {"ok": True, "client": fake_client},
        )
        result = _parse(
            aiutils_messages._handle_messages(
                {
                    "model": "m",
                    "max_tokens": 10,
                    "messages": [{"role": "user", "content": "hi"}],
                    "system": "be brief",
                }
            )
        )
        assert result["content"] == "hello\nworld"
        assert result["stop_reason"] == "end_turn"
        assert result["usage"] == {"input_tokens": 5, "output_tokens": 2}
        assert result["model"] == "m"
        assert result["dt_consumed"] == 0
        assert fake_client.messages.calls == [
            {
                "model": "m",
                "max_tokens": 10,
                "messages": [{"role": "user", "content": "hi"}],
                "system": "be brief",
            }
        ]
        assert cost_calls == ["model:m"]

    def test_requirements_false_when_messages_namespace_missing(self, monkeypatch):
        monkeypatch.setattr(aiutils_client, "api_key", lambda: "test-key")
        monkeypatch.setitem(sys.modules, "aiutils_sdk.messages", None)
        assert aiutils_client.check_aiutils_messages_requirements() is False

    def test_requirements_false_without_api_key(self, monkeypatch):
        monkeypatch.setattr(aiutils_client, "api_key", lambda: None)
        assert aiutils_client.check_aiutils_messages_requirements() is False

    def test_requirements_true_when_available(self, monkeypatch):
        monkeypatch.setattr(aiutils_client, "api_key", lambda: "test-key")
        assert aiutils_client.check_aiutils_messages_requirements() is True
