"""Contract tests binding the Track C P1 OSS skills to what they document.

playwright-cli, apify-mcp, and humanizer are OFF-BY-DEFAULT capabilities. A skill
is documentation the model executes, so an inaccuracy is a bug: these tests
assert each skill (a) has the frontmatter the real loader reads, (b) parses
through the real skill loader, (c) documents its install/use and off-by-default
nature, and (d) stays scoped to authorized use. apify-mcp additionally must be
documented off-by-default in the config example and require an APIFY_TOKEN.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2] / "optional-skills"

SKILLS = {
    "playwright-cli": {
        "dir": ROOT / "web-development" / "playwright-cli",
        "cmd": "npx playwright",
        "license": "apache-2.0",
    },
    "apify-mcp": {
        "dir": ROOT / "mcp" / "apify-mcp",
        "cmd": "npx apify-mcp-server",
        "license": "mit",
        "needs_token": True,
    },
    "humanizer": {
        "dir": ROOT / "communication" / "humanizer",
        "cmd": "python3",
        "license": "mit",
    },
}
CONFIG_EXAMPLE = Path(__file__).resolve().parents[2] / "cli-config.yaml.example"


def _raw(spec) -> str:
    p = spec["dir"] / "SKILL.md"
    assert p.exists(), f"skill missing at {p}"
    return p.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def skills_raw() -> dict:
    return {name: _raw(spec) for name, spec in SKILLS.items()}


@pytest.fixture(scope="module")
def skills_flat(skills_raw) -> dict:
    return {n: re.sub(r"\s+", " ", r).lower() for n, r in skills_raw.items()}


@pytest.fixture(scope="module")
def skills_fm(skills_raw) -> dict:
    yaml = pytest.importorskip("yaml")
    out = {}
    for name, raw in skills_raw.items():
        m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        assert m, f"{name}: skill has no frontmatter block"
        out[name] = yaml.safe_load(m.group(1))
    return out


@pytest.mark.parametrize("name", list(SKILLS))
def test_frontmatter_has_the_fields_the_loader_reads(skills_fm, name):
    fm = skills_fm[name]
    for key in ("name", "description", "version", "prerequisites"):
        assert key in fm, f"{name}: frontmatter missing {key!r}"
    assert fm["name"] == name


@pytest.mark.parametrize("name", list(SKILLS))
def test_parses_through_the_real_skill_loader(skills_raw, name):
    import tools.skills_tool as st

    fm, body = st._parse_frontmatter(skills_raw[name][:4000])
    assert fm.get("name") == name, f"{name}: loader name mismatch"
    assert body.strip(), f"{name}: body empty after frontmatter parsing"
    assert st.skill_matches_platform(fm), f"{name}: excluded on this platform"


@pytest.mark.parametrize("name", list(SKILLS))
def test_documents_off_by_default_and_prereq(skills_flat, skills_fm, name):
    flat = skills_flat[name]
    spec = SKILLS[name]
    assert "off by default" in flat or "off-by-default" in flat, name
    # The install command must appear so the user can actually enable it.
    assert spec["cmd"] in flat, f"{name}: install/use command missing"
    # License declared in frontmatter.
    assert spec["license"] in flat or spec["license"] in str(skills_fm[name]), name


@pytest.mark.parametrize("name", list(SKILLS))
def test_documents_scope_limits(skills_flat, name):
    """Each skill must keep use scoped to authorized, non-abusive purpose.

    The guard phrases are per-skill appropriate: playwright and apify involve
    external access (need authorization + target scope), while humanizer is
    local text processing (needs meaning preservation + no fabrication).
    """
    flat = skills_flat[name]
    common = ("scope", "fabricat")
    for phrase in common:
        assert phrase in flat, f"{name}: guard missing: {phrase!r}"
    if name in ("playwright-cli", "apify-mcp"):
        for phrase in ("authorized", "exfiltrat" if name == "playwright-cli" else "terms"):
            assert phrase in flat, f"{name}: access guard missing: {phrase!r}"
    if name == "humanizer":
        for phrase in ("meaning", "facts", "voice"):
            assert phrase in flat, f"{name}: meaning-preservation guard missing: {phrase!r}"


def test_apify_requires_token_and_is_off_in_config(skills_flat):
    flat = skills_flat["apify-mcp"]
    assert "apify_token" in flat, "apify-mcp must document the required token"
    assert "off-by-default" in flat or "off by default" in flat

    assert CONFIG_EXAMPLE.exists()
    low = CONFIG_EXAMPLE.read_text(encoding="utf-8").lower()
    assert "apify-mcp-server" in low
    assert "#   apify:" in low, "apify server block must be commented (off by default)"
    assert "apify_token" in low
    assert "off by default" in low


def test_playwright_documents_browser_install(skills_flat):
    flat = skills_flat["playwright-cli"]
    assert "install chromium" in flat or "playwright install" in flat


def test_humanizer_documents_meaning_preservation(skills_flat):
    flat = skills_flat["humanizer"]
    assert "meaning" in flat or "preserve" in flat or "facts" in flat
