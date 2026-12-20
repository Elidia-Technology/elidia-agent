"""Unit tests for truncate_keeping_curated_floor().

The /model picker caps each provider at ``max_models``. For providers whose
catalog is curated-plus-models.dev, a plain ``model_ids[:max_models]`` slice
can push every curated-only entry past the cut (opencode-go: 61 merged models
against a 50 cap). These tests pin the helper's contract directly so the
picker-level regression cannot come back through a different code path.
"""

import elidia_cli.models as models
from elidia_cli.models import truncate_keeping_curated_floor


CURATED = ["curated-a", "curated-b", "curated-c"]


def _fake_provider(monkeypatch, name="fake-provider", preferred=True):
    monkeypatch.setitem(models._PROVIDER_MODELS, name, list(CURATED))
    if preferred:
        monkeypatch.setattr(
            models, "_MODELS_DEV_PREFERRED", set(models._MODELS_DEV_PREFERRED) | {name}
        )
    return name


def test_curated_floor_survives_the_cap(monkeypatch):
    provider = _fake_provider(monkeypatch)
    merged = [f"live-{i}" for i in range(6)] + list(CURATED)

    top = truncate_keeping_curated_floor(provider, merged, 5)

    assert len(top) == 5
    assert [m for m in top if m in CURATED] == CURATED
    # The live head keeps its order, only the tail is swapped out.
    assert top[:2] == ["live-0", "live-1"]


def test_order_preserved_when_curated_already_within_cap(monkeypatch):
    provider = _fake_provider(monkeypatch)
    merged = ["live-0"] + list(CURATED) + [f"live-{i}" for i in range(1, 6)]

    assert truncate_keeping_curated_floor(provider, merged, 5) == merged[:5]


def test_no_cap_returns_full_list(monkeypatch):
    provider = _fake_provider(monkeypatch)
    merged = [f"live-{i}" for i in range(10)] + list(CURATED)

    assert truncate_keeping_curated_floor(provider, merged, None) == merged
    assert truncate_keeping_curated_floor(provider, merged, 0) == merged


def test_list_within_cap_is_returned_untouched(monkeypatch):
    provider = _fake_provider(monkeypatch)
    merged = ["live-0", "live-1"]

    assert truncate_keeping_curated_floor(provider, merged, 50) == merged


def test_non_preferred_provider_keeps_live_list_authoritative(monkeypatch):
    provider = _fake_provider(monkeypatch, preferred=False)
    merged = [f"live-{i}" for i in range(6)] + list(CURATED)

    top = truncate_keeping_curated_floor(provider, merged, 5)

    # The live catalog is authoritative here: a curated name it omits stays out.
    assert top == merged[:5]
    assert not any(m in CURATED for m in top)


def test_returns_a_copy_so_callers_cannot_mutate_the_catalog(monkeypatch):
    provider = _fake_provider(monkeypatch)
    merged = ["live-0", "live-1"]

    top = truncate_keeping_curated_floor(provider, merged, 50)
    top.append("injected")

    assert merged == ["live-0", "live-1"]
