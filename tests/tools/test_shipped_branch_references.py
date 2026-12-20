"""Guard: every published URL points at the branch the repo actually ships on.

Both GitHub remotes (``Elidia-Technology/elidia-agent`` and
``Elidia-Technology/elidia-agent-cli-v2``) have a single default branch —
``master`` — and no ``main`` at all. Any install one-liner, upgrade hint or
docs pointer that names ``.../elidia-agent/main/...`` therefore 404s for the
user who copy-pastes it.

``elidia_constants.DEFAULT_UPDATE_BRANCH`` is the single source of truth for
that branch name. These tests fail if a URL drifts away from it, so the
``main``-vs-``master`` breakage cannot silently come back.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from elidia_constants import DEFAULT_UPDATE_BRANCH

ROOT = Path(__file__).resolve().parents[2]

# Trees that ship user-facing install copy or executable URL literals.
SCAN_ROOTS = (
    "docs",
    "website/docs",
    "website/i18n",
    "website/scripts",
    "skills",
    "elidia_cli",
    "scripts",
    "apps",
)
SCAN_SUFFIXES = {".md", ".mdx", ".txt", ".py", ".sh", ".ps1", ".cmd", ".json", ".yml", ".yaml"}
SKIP_PARTS = {".git", ".venv", "node_modules", "web_dist", "__pycache__", ".pytest_cache"}

# Every GitHub repo this project publishes from has ``master`` as its only
# branch. A raw.githubusercontent.com URL that names ``main`` returns 404, so
# these are all the same defect. ``elidia-agent-cli-v2`` is still referenced by
# the Windows installer wrapper, so it must be covered too.
BROKEN_URL_PATTERNS = (
    "Elidia-Technology/elidia-agent/main/",
    "Elidia-Technology/elidia-agent-cli-v2/main/",
)


def _scanned_files() -> list[Path]:
    files: list[Path] = []
    for rel in SCAN_ROOTS:
        base = ROOT / rel
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if not path.is_file() or path.suffix not in SCAN_SUFFIXES:
                continue
            if SKIP_PARTS & set(path.parts):
                continue
            files.append(path)
    for name in ("README.md", "README.in.md", "CONTRIBUTING.md"):
        path = ROOT / name
        if path.is_file():
            files.append(path)
    return files


def test_default_update_branch_is_master():
    """The shipped branch is ``master``; the constant must not drift to ``main``."""
    assert DEFAULT_UPDATE_BRANCH == "master"


def _broken_urls_in(text: str) -> list[str]:
    """Return every published URL in ``text`` that names a nonexistent branch."""
    return [pattern for pattern in BROKEN_URL_PATTERNS if pattern in text]


def test_no_reference_to_nonexistent_main_branch():
    """No shipped file may link to a raw.githubusercontent URL on ``main`` (404)."""
    offenders = []
    for path in _scanned_files():
        text = path.read_text(encoding="utf-8", errors="ignore")
        if _broken_urls_in(text):
            offenders.append(str(path.relative_to(ROOT)))
    assert offenders == [], (
        "These files still point at the nonexistent 'main' branch; they must "
        f"use '{DEFAULT_UPDATE_BRANCH}' instead: {offenders}"
    )


def test_the_guard_detects_both_published_repos():
    """Mutation check: the detector must fire on the real breakage and stay
    quiet on legitimate ``main`` words (argparse scopes, branch bookkeeping).

    Without this, the sweep test above would pass even if its patterns were
    mistyped, which is exactly how the ``.mdx`` homepage slipped through the
    first version of this guard.
    """
    assert _broken_urls_in(
        "https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/main/scripts/install.sh"
    )
    assert _broken_urls_in(
        "https://raw.githubusercontent.com/Elidia-Technology/elidia-agent-cli-v2/main/scripts/install.ps1"
    )
    assert not _broken_urls_in('add_argument("--scope", default="main")')
    assert not _broken_urls_in('active_branches.add("main")')
    assert not _broken_urls_in(
        "https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/master/scripts/install.sh"
    )


@pytest.mark.parametrize(
    "rel",
    [
        "docs/installation.md",
        "website/docs/getting-started/installation.md",
        # The docs homepage carries the primary copy-paste one-liners.
        "website/docs/index.mdx",
        "website/i18n/zh-Hans/docusaurus-plugin-content-docs/current/index.mdx",
    ],
)
def test_install_docs_point_at_shipped_branch(rel):
    """The copy-paste installer URLs must resolve on the shipped branch."""
    text = (ROOT / rel).read_text(encoding="utf-8")
    expected = f"Elidia-Technology/elidia-agent/{DEFAULT_UPDATE_BRANCH}/scripts/install."
    assert expected in text, f"{rel} does not reference {expected}"
