"""Tests for elidia_cli.marketplace — access check and unified catalogue.

The access check must reflect what the DC API actually says: a rejected key is
``invalid``, an outage is ``unreachable``, and a missing key/SDK never becomes
a silent "valid". Nothing here touches the network — ``tools.aiutils_client``
is replaced with a fake client per test.
"""

from __future__ import annotations

import json
import uuid

import pytest

from elidia_cli import marketplace
from tools import aiutils_client



class AuthenticationError(Exception):
    """Mirrors the SDK exception name; the body must never be surfaced."""


class ForbiddenError(Exception):
    def __init__(self, message="ACCESS-BODY-SECRET"):
        super().__init__(message)
        self.status_code = 403


class ProviderError(Exception):
    def __init__(self, message="provider down", status_code=502):
        super().__init__(message)
        self.status_code = status_code


class RateLimitError(Exception):
    pass


class _FakeClient:
    def __init__(self, account=None, exc=None):
        self._account = account or {"id": "acct_1", "display_name": "Ada", "account_type": "team"}
        self._exc = exc
        self.closed = False

    @property
    def account(self):
        return self

    def me(self):
        if self._exc is not None:
            raise self._exc
        return dict(self._account)

    def close(self):
        self.closed = True


@pytest.fixture(autouse=True)
def _unique_key(monkeypatch):
    """A key per test, so the access cache can never leak between tests."""
    key = f"ak-dev-test-{uuid.uuid4().hex}"
    monkeypatch.setattr(aiutils_client, "api_key", lambda: key)
    return key


def _install(monkeypatch, *, sdk_ready=True, client=None):
    """Point the marketplace at a fake client. Returns it."""
    fake = client if client is not None else _FakeClient()
    monkeypatch.setattr(aiutils_client, "check_aiutils_requirements", lambda: sdk_ready)
    monkeypatch.setattr(aiutils_client, "get_client", lambda base_url=None: fake)
    return fake


def test_no_key_is_reported_without_calling_the_api(monkeypatch):
    monkeypatch.setattr(aiutils_client, "api_key", lambda: None)

    def _explode(*_args, **_kwargs):
        raise AssertionError("no key must not construct a client")

    monkeypatch.setattr(aiutils_client, "get_client", _explode)

    state = marketplace.verify_access()

    assert state["status"] == "no_key"
    assert "Settings → Keys" in state["message"]


def test_a_missing_sdk_is_not_reported_as_a_bad_key(monkeypatch):
    _install(monkeypatch, sdk_ready=False)

    state = marketplace.verify_access()

    assert state["status"] == "no_sdk"


def test_a_valid_key_reports_the_account_and_never_the_key(monkeypatch, _unique_key):
    fake = _install(monkeypatch)

    state = marketplace.verify_access(force=True)

    assert state["status"] == "valid"
    assert state["account"] == {"id": "acct_1", "display_name": "Ada", "account_type": "team"}
    assert fake.closed is True
    assert _unique_key not in json.dumps(state)


def test_the_result_is_cached_and_force_bypasses_it(monkeypatch):
    calls = []

    class Counting(_FakeClient):
        def me(self):
            calls.append(1)
            return super().me()

    _install(monkeypatch, client=Counting())

    marketplace.verify_access(force=True)
    marketplace.verify_access()
    assert len(calls) == 1

    marketplace.verify_access(force=True)
    assert len(calls) == 2


def test_replacing_the_key_rechecks_immediately(monkeypatch):
    calls = []

    class Counting(_FakeClient):
        def me(self):
            calls.append(1)
            return super().me()

    fake = Counting()
    key = {"value": "ak-dev-test-0000000000000000"}
    _install(monkeypatch, client=fake)
    monkeypatch.setattr(aiutils_client, "api_key", lambda: key["value"])

    marketplace.verify_access()
    key["value"] = "ak-dev-test-1111111111111111"
    marketplace.verify_access()

    assert len(calls) == 2


@pytest.mark.parametrize(
    ("exc", "status"),
    [
        (AuthenticationError("Invalid or expired API key"), "invalid"),
        (ForbiddenError(), "invalid"),
        (RateLimitError("slow down"), "throttled"),
        (ProviderError(), "unreachable"),
        (ConnectionError("no route"), "unreachable"),
    ],
)
def test_failures_are_classified_and_never_echo_the_body(monkeypatch, exc, status):
    _install(monkeypatch, client=_FakeClient(exc=exc))

    state = marketplace.verify_access(force=True)

    assert state["status"] == status
    assert "ACCESS-BODY-SECRET" not in state["message"]
    assert "Invalid or expired" not in state["message"]


def test_require_access_raises_with_the_state_attached(monkeypatch):
    _install(monkeypatch)
    monkeypatch.setattr(aiutils_client, "api_key", lambda: None)

    with pytest.raises(marketplace.MarketplaceAccessError) as caught:
        marketplace.require_access()

    assert caught.value.state["status"] == "no_key"


def test_catalogue_reports_real_counts_and_no_system_prompts():
    config = {
        "agent": {"personalities": {}},
        "display": {"personality": "accountant"},
    }

    data = marketplace.catalogue(config)

    assert set(data) >= {"counts", "personas", "skills", "mcp", "sources", "generated_at"}
    assert data["counts"]["personas"] == len(data["personas"])
    assert data["counts"]["skills"] == len(data["skills"])
    assert data["counts"]["mcp"] == len(data["mcp"])
    assert data["personas"], "the built-in persona catalogue must not be empty"

    for row in data["personas"]:
        assert "prompt" not in row
        assert row["title"]
    assert any(row["selected"] for row in data["personas"])


def test_catalogue_rows_carry_the_state_the_ui_renders():
    data = marketplace.catalogue({"agent": {}, "display": {}})

    for row in data["skills"]:
        assert row["state"] in ("ready", "setup_needed")
        assert isinstance(row["recommended_by"], list)

    for row in data["mcp"]:
        assert row["transport"]
        assert isinstance(row["required_env"], list)
        assert isinstance(row["installed"], bool)


def test_catalogue_lists_optional_skills_separately_from_installed():
    data = marketplace.catalogue({"agent": {}, "display": {}})

    installed = {row["name"] for row in data["skills"]}
    optional = data["optional_skills"]

    assert data["counts"]["skills"] == len(data["skills"])
    assert data["counts"]["skills_optional"] == len(optional)
    assert optional, "the repo ships optional-skills/ — they must be browsable"

    for row in optional:
        assert set(row) == {"name", "category", "description", "identifier"}
        assert row["identifier"].startswith("official/")
        assert row["name"] not in installed, "an installed skill is not optional any more"


def test_optional_skills_are_installable_identifiers_from_the_official_source():
    from tools.skills_hub import OptionalSkillSource

    source = OptionalSkillSource()
    data = marketplace.catalogue({"agent": {}, "display": {}})

    for row in data["optional_skills"]:
        bundle = source.fetch(row["identifier"])
        assert bundle is not None, f"{row['identifier']} does not resolve in the official source"
        assert bundle.source == "official"
