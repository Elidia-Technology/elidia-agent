"""Unit tests for ``tools.portal_tool_proxy`` mapping + catalog fetch.

AIUT-3286 — the proxy must forward an explicit ``model`` (the FAL endpoint_id
the user picked from ``list_media_models``) to the portal's media tools, and
must map ``generate_3d`` so 3D generation is billed to portal credits. These
tests pin the pure mapping/formatting functions and the read-only catalog
fetch without any network or portal-mode config.
"""
from __future__ import annotations

import json

import pytest

from tools import portal_tool_proxy as px


# ── Tool-name mapping ───────────────────────────────────────────────


def test_map_tool_name_maps_all_four_media_tools():
    assert px._map_tool_name("image_generate") == "generate_image"
    assert px._map_tool_name("video_generate") == "generate_video"
    assert px._map_tool_name("text_to_speech") == "generate_audio"
    assert px._map_tool_name("generate_3d") == "generate_3d"
    assert px._map_tool_name("web_search") is None


def test_proxied_tools_includes_generate_3d():
    assert "generate_3d" in px._PROXIED_TOOLS
    assert {"image_generate", "video_generate", "text_to_speech", "generate_3d"} <= px._PROXIED_TOOLS


# ── Argument mapping (model pass-through) ───────────────────────────


def test_map_arguments_forwards_explicit_model_for_image():
    args = {"prompt": "a cat", "aspect_ratio": "portrait", "model": "fal-ai/flux-2-pro"}
    mapped = px._map_arguments("image_generate", args)
    assert mapped["model"] == "fal-ai/flux-2-pro"
    assert mapped["prompt"] == "a cat"
    assert mapped["aspect_ratio"] == "portrait"
    assert mapped["quality"] == "standard"


def test_map_arguments_omits_model_when_absent():
    mapped = px._map_arguments("image_generate", {"prompt": "a cat"})
    assert "model" not in mapped


def test_map_arguments_for_video_and_tts_and_3d():
    assert px._map_arguments("video_generate", {"prompt": "p", "model": "m1"})["model"] == "m1"
    # text_to_speech: text -> prompt, and model forwarded
    tts = px._map_arguments("text_to_speech", {"text": "hello", "model": "m2", "audio_type": "music"})
    assert tts["prompt"] == "hello"
    assert tts["model"] == "m2"
    assert tts["audio_type"] == "music"
    assert px._map_arguments("generate_3d", {"prompt": "p", "model": "m3"})["model"] == "m3"


def test_map_arguments_unknown_tool_returns_args_unchanged():
    args = {"query": "x"}
    assert px._map_arguments("web_search", args) == args


# ── Result formatting ───────────────────────────────────────────────


def test_format_result_for_generate_3d():
    result = px._format_result("generate_3d", {"status": "completed", "urls": ["https://cdn/m.glb"]})
    parsed = json.loads(result)
    assert parsed["success"] is True
    assert parsed["model_3d"] == "https://cdn/m.glb"


def test_format_result_error():
    result = px._format_result("image_generate", {"status": "error", "error": "Insufficient credits"})
    parsed = json.loads(result)
    assert parsed["success"] is False
    assert parsed["error"] == "Insufficient credits"


# ── fetch_media_models ──────────────────────────────────────────────


class _FakeResponse:
    def __init__(self, status_code=200, body=None, text=""):
        self.status_code = status_code
        self._body = body
        self.text = text

    def json(self):
        return self._body


def test_fetch_media_models_returns_data_on_200(monkeypatch):
    monkeypatch.setattr(px, "_is_portal_mode", lambda: True)
    monkeypatch.setattr(px, "_get_gateway_token", lambda: "tok")
    captured = {}

    class _FakeClient:
        def __init__(self, *a, **k):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def get(self, url, headers):
            captured["url"] = url
            captured["headers"] = headers
            return _FakeResponse(200, body={"data": {"image": [{"id": "x"}]}})

    import httpx
    monkeypatch.setattr(httpx, "Client", _FakeClient)

    data = px.fetch_media_models()
    assert data == {"image": [{"id": "x"}]}
    assert captured["url"].endswith("/agent-v2/v1/media/models")
    assert captured["headers"]["X-Gateway-Token"] == "tok"


def test_fetch_media_models_returns_none_when_not_portal_mode(monkeypatch):
    monkeypatch.setattr(px, "_is_portal_mode", lambda: False)
    assert px.fetch_media_models() is None


def test_fetch_media_models_returns_none_on_http_error(monkeypatch):
    monkeypatch.setattr(px, "_is_portal_mode", lambda: True)
    monkeypatch.setattr(px, "_get_gateway_token", lambda: "tok")

    class _FakeClient:
        def __init__(self, *a, **k):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def get(self, url, headers):
            return _FakeResponse(500, body=None, text="boom")

    import httpx
    monkeypatch.setattr(httpx, "Client", _FakeClient)

    assert px.fetch_media_models() is None


def test_fetch_media_models_returns_none_on_exception(monkeypatch):
    monkeypatch.setattr(px, "_is_portal_mode", lambda: True)
    monkeypatch.setattr(px, "_get_gateway_token", lambda: "tok")

    def _boom(*a, **k):
        raise RuntimeError("unreachable")

    import httpx
    monkeypatch.setattr(httpx, "Client", _boom)

    assert px.fetch_media_models() is None
