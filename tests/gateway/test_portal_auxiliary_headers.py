"""Auxiliary calls must identify the portal user (AIUT-3310).

The portal resolves the billing user from `X-Portal-User-Id` and authenticates
with `X-Gateway-Token`. The main client sets both; the auxiliary client — used
by `vision_analyze` — did not, so the portal answered

    400 user_id required (body field or X-Portal-User-Id header)

and the agent reported to the user that it could not see their attached image.
"""
from __future__ import annotations

import pytest

from agent.auxiliary_client import _portal_default_headers


class TestPortalHeaders:

    def test_gateway_token_is_sent(self):
        assert _portal_default_headers("tok-123")["X-Gateway-Token"] == "tok-123"

    def test_no_token_yields_no_token_header(self):
        assert "X-Gateway-Token" not in _portal_default_headers("")

    def test_user_id_comes_from_the_session(self, monkeypatch):
        import gateway.session_context as sc

        monkeypatch.setattr(
            sc, "get_session_env",
            lambda key, default="": "4" if key == "ELIDIA_SESSION_USER_ID" else default,
        )
        assert _portal_default_headers("tok")["X-Portal-User-Id"] == "4"

    def test_absent_session_user_is_omitted_not_faked(self, monkeypatch):
        import gateway.session_context as sc

        monkeypatch.setattr(sc, "get_session_env", lambda key, default="": "")
        assert "X-Portal-User-Id" not in _portal_default_headers("tok")

    def test_never_raises(self, monkeypatch):
        """This runs while building a client mid-conversation."""
        import gateway.session_context as sc

        def boom(key, default=""):
            raise RuntimeError("no session")

        monkeypatch.setattr(sc, "get_session_env", boom)
        out = _portal_default_headers("tok")
        assert out == {"X-Gateway-Token": "tok"}, (
            "a session-context failure must not take down the tool being run"
        )


class TestWiring:
    """The bug was a missing branch, so pin both construction sites."""

    def test_both_auxiliary_sites_handle_the_portal_provider(self):
        from pathlib import Path

        src = Path("agent/auxiliary_client.py").read_text()
        assert src.count('elif provider_id == "portal":') == 2
        assert src.count("_portal_default_headers(api_key)") == 2
