"""Contract tests binding the REA skill to the capability it documents.

rea is an OFF-BY-DEFAULT, sensitive capability (reverse engineering). A skill is
documentation the model executes, so an inaccuracy is a bug: these tests assert
the skill (a) has the frontmatter the real loader reads, (b) parses through the
real skill loader, and (c) actually contains the authorization gate and
conscious-use disclaimer that make the capability safe to use — and that the
config example keeps it off by default and documents the guardrail.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

SKILL_PATH = (
    Path(__file__).resolve().parents[2]
    / "optional-skills" / "security" / "rea" / "SKILL.md"
)
DISCLAIMER_PATH = (
    Path(__file__).resolve().parents[2]
    / "optional-skills" / "security" / "rea" / "references" / "rea-disclaimer.md"
)
CONFIG_EXAMPLE = (
    Path(__file__).resolve().parents[2] / "cli-config.yaml.example"
)


@pytest.fixture(scope="module")
def raw() -> str:
    assert SKILL_PATH.exists(), f"skill missing at {SKILL_PATH}"
    return SKILL_PATH.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def flat(raw) -> str:
    """Whitespace-collapsed lowercase text for phrase matching."""
    return re.sub(r"\s+", " ", raw).lower()


@pytest.fixture(scope="module")
def frontmatter(raw):
    m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
    assert m, "skill has no frontmatter block"
    yaml = pytest.importorskip("yaml")
    return yaml.safe_load(m.group(1))


def test_frontmatter_has_the_fields_the_loader_reads(frontmatter):
    for key in ("name", "description", "version", "prerequisites"):
        assert key in frontmatter, f"frontmatter missing {key!r}"
    assert frontmatter["name"] == "rea"


def test_parses_through_the_real_skill_loader(raw):
    """Guards against a frontmatter change the loader silently drops."""
    import tools.skills_tool as st

    fm, body = st._parse_frontmatter(raw[:4000])
    assert fm.get("name") == "rea"
    assert body.strip(), "skill body is empty after frontmatter parsing"
    assert st.skill_matches_platform(fm), "skill excluded on this platform"


def test_documents_the_authorization_gate(flat):
    """The gate must require explicit authorization before any analysis."""
    assert "authorization gate" in flat
    assert "explicit" in flat and "authorized" in flat
    assert "do not run any" in flat or "do not" in flat
    assert "refuse" in flat
    # The gate must be a confirm/deny the user consciously answers.
    assert "confirm" in flat and "deny" in flat


def test_documents_the_conscious_use_disclaimer(flat):
    """The skill must reference the disclaimer the user must acknowledge."""
    assert "conscious-use disclaimer" in flat
    assert "rea-disclaimer.md" in flat


def test_documents_off_by_default_and_local_only(flat):
    """rea must be OFF by default and local-only (no portal/DC form)."""
    assert "off by default" in flat
    assert "local-only" in flat
    assert "npx rea-agents" in flat


def test_documents_scope_limits(flat):
    """The skill must refuse unlawful / unauthorized / weaponization uses."""
    for phrase in ("authorized", "lawful", "drm", "weaponization"):
        assert phrase in flat, f"scope limit missing: {phrase!r}"


def test_disclaimer_reference_has_the_notice():
    assert DISCLAIMER_PATH.exists(), f"disclaimer missing at {DISCLAIMER_PATH}"
    text = re.sub(r"\s+", " ", DISCLAIMER_PATH.read_text(encoding="utf-8")).lower()
    assert "not legal advice" in text
    assert "authorized" in text
    assert "dmca" in text          # US anti-circumvention regime
    assert "your sole responsibility" in text or "sole responsibility" in text
    assert "confirm" in text       # the user must affirm before proceeding


def test_config_example_keeps_rea_off_by_default():
    assert CONFIG_EXAMPLE.exists()
    text = CONFIG_EXAMPLE.read_text(encoding="utf-8")
    low = text.lower()
    # The rea block is documented but commented out (off by default).
    assert "rea-agents" in low
    assert "#   rea:" in low, "rea server block must be commented (off by default)"
    assert "# off by default" in low
    assert "sensitive capability" in low
    assert "drm" in low or "authorized" in low  # guardrail note present
