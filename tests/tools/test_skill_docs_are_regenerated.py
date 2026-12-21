"""Guard: the committed skill docs are exactly what the generator emits.

``website/scripts/generate-skill-docs.py`` turns every ``skills/**/SKILL.md``
and ``optional-skills/**/SKILL.md`` into a Docusaurus page and rewrites the two
catalog pages plus the sidebar. Nothing ran that generator on merge, so the
published site drifted from the tree: ten shipped skills had no page at all
(the whole bundled ``aiutils/`` family — the DC-API audio/image/video and
knowledge-base skills — plus ``deep-research``, ``humanizer``, ``apify-mcp``,
``rea`` and ``playwright-cli``), a kanban skill was missing a whole
"Goal-mode cards" section, and the sidebar had no entries for any of it.

These tests generate into a temporary tree and fail if the result differs from
what is committed, so a skills PR that forgets to regenerate is caught here
instead of shipping an incomplete docs site.
"""

from __future__ import annotations

import importlib.util
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "website" / "scripts" / "generate-skill-docs.py"
SKILL_PAGES_REL = Path("website") / "docs" / "user-guide" / "skills"
INDEX_FILES = (
    "website/docs/reference/skills-catalog.md",
    "website/docs/reference/optional-skills-catalog.md",
    "website/sidebars.ts",
)


def _load_generator():
    """Import the generator by path (``website/scripts`` is not a package)."""
    spec = importlib.util.spec_from_file_location("generate_skill_docs", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def generated(tmp_path_factory) -> Path:
    """Run the generator against the real skills but a throwaway docs tree."""
    tmp = tmp_path_factory.mktemp("skilldocs")
    mod = _load_generator()
    site = tmp / "website"
    (site / "docs" / "reference").mkdir(parents=True)
    shutil.copy2(ROOT / "website" / "sidebars.ts", site / "sidebars.ts")
    # ``SKILL_SOURCES`` was bound at import from the real repo, so the skills
    # are read from the checkout while every output lands under ``tmp``.
    mod.REPO = tmp
    mod.DOCS = site / "docs"
    mod.SKILLS_PAGES = site / "docs" / "user-guide" / "skills"
    mod.main()
    return tmp


def _page_drift(produced_root: Path, repo_root: Path) -> tuple[list[str], list[str]]:
    """Return (pages the generator emits that are not committed, stale pages)."""
    produced = produced_root / SKILL_PAGES_REL
    missing: list[str] = []
    stale: list[str] = []
    for path in sorted(produced.rglob("*.md")):
        rel = path.relative_to(produced_root)
        committed = repo_root / rel
        if not committed.is_file():
            missing.append(str(rel))
        elif committed.read_text(encoding="utf-8") != path.read_text(encoding="utf-8"):
            stale.append(str(rel))
    return missing, stale


@pytest.mark.timeout(120)  # overrides the global --timeout=30; renders ~190 pages
def test_every_generated_skill_page_is_committed(generated):
    """A skill that ships without its page leaves the docs site incomplete."""
    missing, stale = _page_drift(generated, ROOT)
    assert missing == [], (
        "These shipped skills have no committed docs page; run "
        f"`python website/scripts/generate-skill-docs.py`: {missing}"
    )
    assert stale == [], (
        "These committed skill pages differ from what the generator emits "
        f"(the SKILL.md changed); regenerate them: {stale}"
    )


@pytest.mark.parametrize("rel", INDEX_FILES)
def test_generated_index_files_are_committed(generated, rel):
    """The catalogs and the sidebar must list every generated page."""
    produced = generated / rel
    committed = ROOT / rel
    assert produced.is_file(), f"the generator did not write {rel}"
    assert committed.is_file(), f"{rel} is not committed"
    assert produced.read_text(encoding="utf-8") == committed.read_text(encoding="utf-8"), (
        f"{rel} is out of date with the skills tree; run "
        "`python website/scripts/generate-skill-docs.py`"
    )


def test_the_docs_guard_detects_the_defects_it_sweeps(tmp_path):
    """Mutation check: a page that exists in only one tree must be reported."""
    repo = tmp_path / "repo"
    produced = tmp_path / "produced"
    page_rel = SKILL_PAGES_REL / "bundled" / "demo" / "demo-skill.md"
    (repo / page_rel).parent.mkdir(parents=True)
    (produced / page_rel).parent.mkdir(parents=True)
    (repo / page_rel).write_text("old\n", encoding="utf-8")
    (produced / page_rel).write_text("new\n", encoding="utf-8")
    missing, stale = _page_drift(produced, repo)
    assert missing == [] and stale == [str(page_rel)]

    (repo / page_rel).unlink()
    missing, stale = _page_drift(produced, repo)
    assert missing == [str(page_rel)] and stale == []

    (repo / page_rel).write_text("new\n", encoding="utf-8")
    assert _page_drift(produced, repo) == ([], [])
