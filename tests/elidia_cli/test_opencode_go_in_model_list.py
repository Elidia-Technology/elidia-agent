"""Test that opencode-go appears in /model list when credentials are set."""

import os
from unittest.mock import patch

from elidia_cli.model_switch import list_authenticated_providers


# Minimum set of models that must be present for opencode-go no matter
# whether the picker sourced its list from curated-only or curated+models.dev.
# The curated list in elidia_cli/models.py defines the floor; models.dev only
# ever adds names on top of it via _merge_with_models_dev.
_OPENCODE_GO_REQUIRED = {
    "kimi-k2.6",
    "kimi-k2.5",
    "glm-5.1",
    "glm-5",
    "mimo-v2-pro",
    "mimo-v2-omni",
    "minimax-m2.7",
    "minimax-m2.5",
}


@patch.dict(os.environ, {"OPENCODE_GO_API_KEY": "test-key"}, clear=False)
def test_opencode_go_appears_when_api_key_set():
    """opencode-go should appear in list_authenticated_providers when OPENCODE_GO_API_KEY is set."""
    providers = list_authenticated_providers(current_provider="openrouter", max_models=50)

    # Find opencode-go in results
    opencode_go = next((p for p in providers if p["slug"] == "opencode-go"), None)

    assert opencode_go is not None, "opencode-go should appear when OPENCODE_GO_API_KEY is set"
    # Behavior check: the curated floor must be present. The list may also
    # include extra models.dev entries (e.g. mimo-v2.5-pro) when the registry
    # is reachable — that's the whole point of the models.dev-preferred merge
    # introduced for opencode-go, so don't pin to an exact list here.
    present = set(opencode_go["models"])
    missing = _OPENCODE_GO_REQUIRED - present
    assert not missing, (
        f"opencode-go picker should include the curated floor; missing: {sorted(missing)}. "
        f"Got: {opencode_go['models']}"
    )
    # opencode-go can appear as "built-in" (from PROVIDER_TO_MODELS_DEV when
    # models.dev is reachable) or "elidia" (from ELIDIA_OVERLAYS fallback when
    # the API is unavailable, e.g. in CI).
    assert opencode_go["source"] in {"built-in", "elidia"}


def test_opencode_go_not_appears_when_no_creds():
    """opencode-go should NOT appear when no credentials are set."""
    # Ensure OPENCODE_GO_API_KEY is not set
    env_without_key = {k: v for k, v in os.environ.items() if k != "OPENCODE_GO_API_KEY"}

    with patch.dict(os.environ, env_without_key, clear=True):
        providers = list_authenticated_providers(current_provider="openrouter")

        # opencode-go should not be in results
        opencode_go = next((p for p in providers if p["slug"] == "opencode-go"), None)
        assert opencode_go is None, "opencode-go should not appear without credentials"


def _preferred_provider(monkeypatch, name, floor):
    """Register ``name`` as a curated-plus-models.dev provider with ``floor``."""
    import elidia_cli.models as models

    monkeypatch.setitem(models._PROVIDER_MODELS, name, list(floor))
    monkeypatch.setattr(
        models,
        "_MODELS_DEV_PREFERRED",
        set(models._MODELS_DEV_PREFERRED) | {name},
    )


def test_truncation_keeps_the_curated_floor(monkeypatch):
    """A catalog larger than the picker window must not cut the floor off."""
    from elidia_cli.models import truncate_keeping_curated_floor

    floor = ["glm-5", "kimi-k2.6"]
    _preferred_provider(monkeypatch, "fake-floor-provider", floor)
    catalog = [f"md-{i}" for i in range(60)]
    merged = catalog + floor

    top = truncate_keeping_curated_floor("fake-floor-provider", merged, 50)

    assert len(top) == 50
    assert set(floor) <= set(top)
    # Order is preserved: the newest catalog entries stay first, the floor
    # members appear at their original relative position.
    assert top == catalog[:48] + floor


def test_truncation_keeps_the_whole_floor_when_members_straddle_the_cut(
    monkeypatch,
):
    """Floor members inside the window must survive rescuing members past it.

    opencode-go's merged catalog is larger than the 50-model picker cap and
    has floor entries on both sides of the cut.  A rescue that only swaps the
    tail for the entries past the cut shortens the head by the rescued count
    and silently drops a floor member sitting inside the window.
    """
    from elidia_cli.models import truncate_keeping_curated_floor

    floor = [f"c-{i}" for i in range(11)]
    _preferred_provider(monkeypatch, "fake-floor-provider", floor)
    head = [f"md-{i}" for i in range(49)]
    head.insert(40, "c-0")
    merged = head + floor[1:]  # 60 entries, 11 of them floor members

    top = truncate_keeping_curated_floor("fake-floor-provider", merged, 50)

    assert len(top) == 50
    assert set(floor) <= set(top)


def test_truncation_is_a_noop_for_short_lists(monkeypatch):
    from elidia_cli.models import truncate_keeping_curated_floor

    _preferred_provider(monkeypatch, "fake-floor-provider", ["b"])
    _preferred_provider(monkeypatch, "wide-floor-provider", ["a", "b", "c"])

    ids = ["a", "b", "c"]
    assert truncate_keeping_curated_floor("fake-floor-provider", ids, 50) == ids
    # No curated list for this provider -> the plain head slice wins.
    assert truncate_keeping_curated_floor("no-floor-provider", ids, 2) == ["a", "b"]
    # The floor alone fills the cap -> the plain head slice wins too.
    assert truncate_keeping_curated_floor("wide-floor-provider", ids, 2) == ["a", "b"]
