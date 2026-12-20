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

import re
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

WORKFLOWS = ROOT / ".github" / "workflows"

# The repository the workflows actually run in (the GitHub remote of this
# clone). Several workflows gated their jobs on ``github.repository ==
# 'AiUtils/elidia-agent'`` — a repository that does not exist — so those jobs
# were skipped on every run.
PUBLISH_REPO = "Elidia-Technology/elidia-agent"

# Ref/trigger spellings that pin a workflow to a branch. ``main`` does not
# exist on either published repository, so a workflow using one never runs
# (or, for ``HEAD:main``, never pushes).
DEAD_WORKFLOW_REF_PATTERNS = (
    "refs/heads/main",
    "branches: [main]",
    "origin/main",
    "HEAD:main",
    "'AiUtils/elidia-agent'",
    # A container-registry path must sit in the repository's own namespace;
    # ``ghcr.io/aiutils/...`` is a GitHub org that does not exist, so every
    # arm64 cache write to it was denied.
    "ghcr.io/aiutils/",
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


def _workflow_files() -> list[Path]:
    """Every GitHub Actions workflow shipped by this repo."""
    return sorted(WORKFLOWS.glob("*.yml")) + sorted(WORKFLOWS.glob("*.yaml"))


def _dead_refs_in(text: str) -> list[str]:
    """Return the branch/repo spellings in ``text`` that can never match."""
    return [pattern for pattern in DEAD_WORKFLOW_REF_PATTERNS if pattern in text]


def test_no_workflow_is_pinned_to_the_nonexistent_main_branch():
    """A workflow triggering on (or pushing to) ``main`` never runs on this repo.

    ``docker-publish.yml`` and ``nix-lockfile-fix.yml`` both triggered on
    ``main``, so the Docker image and the Nix lockfile refresh silently never
    happened. The published images are tagged after the branch too, so a stale
    ``:main`` tag would also publish something nobody pulls.
    """
    offenders = {}
    for path in _workflow_files():
        hits = _dead_refs_in(path.read_text(encoding="utf-8", errors="ignore"))
        if hits:
            offenders[str(path.relative_to(ROOT))] = hits
    assert offenders == {}, (
        f"These workflows are pinned to branch/repo spellings that do not "
        f"exist on {PUBLISH_REPO}; use '{DEFAULT_UPDATE_BRANCH}': {offenders}"
    )


def test_every_workflow_gate_names_the_real_repository():
    """``github.repository == '...'`` guards must name this repo, not a ghost one."""
    gate = re.compile(r"github\.repository == '([^']+)'")
    offenders = {}
    for path in _workflow_files():
        wrong = {
            match
            for match in gate.findall(path.read_text(encoding="utf-8", errors="ignore"))
            if match != PUBLISH_REPO
        }
        if wrong:
            offenders[str(path.relative_to(ROOT))] = sorted(wrong)
    assert offenders == {}, (
        f"These workflows gate on a repository other than {PUBLISH_REPO}, so "
        f"their jobs are skipped on every run: {offenders}"
    )


def test_the_workflow_guard_detects_the_defects_it_sweeps():
    """Mutation check for the two workflow sweeps above.

    Without this, both sweeps would pass if their patterns were mistyped —
    the failure mode that let the ``.mdx`` homepage slip through the first
    version of this file.
    """
    assert _dead_refs_in("on:\n  push:\n    branches: [main]\n")
    assert _dead_refs_in("if: github.ref == 'refs/heads/main'")
    assert _dead_refs_in("git push origin HEAD:main")
    assert _dead_refs_in("git rebase origin/main")
    assert _dead_refs_in("if: github.repository == 'AiUtils/elidia-agent'")
    assert _dead_refs_in(
        "cache-to: type=registry,ref=ghcr.io/aiutils/elidia-agent:buildcache-arm64,mode=max"
    )
    assert not _dead_refs_in(
        "cache-to: type=registry,ref=${{ steps.cache-ref.outputs.ref }},mode=max"
    )
    # A superset trigger that includes the shipped branch is legitimate.
    assert not _dead_refs_in("    branches: [main, master]")
    assert not _dead_refs_in("    branches: [master]")
    assert not _dead_refs_in("git push origin HEAD:master")

