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

# Generated blobs that happen to carry a scanned suffix (VS Code's vendored
# ``mapping.txt`` is 17 MB) cannot hold a hand-written branch or image
# reference, and reading them costs seconds per test.  Every file a human
# maintains is far under this cap.
MAX_SCAN_BYTES = 1 << 20

# Every GitHub repo this project publishes from has ``master`` as its only
# branch. A raw.githubusercontent.com URL that names ``main`` returns 404, so
# these are all the same defect. ``elidia-agent-cli-v2`` is still referenced by
# the Windows installer wrapper, so it must be covered too.
BROKEN_URL_PATTERNS = (
    "Elidia-Technology/elidia-agent/main/",
    "Elidia-Technology/elidia-agent-cli-v2/main/",
    # The same 404, spelled through a GitHub file/directory browser. 370 such
    # links were shipped in the docs before this guard covered them.
    "Elidia-Technology/elidia-agent/tree/main/",
    "Elidia-Technology/elidia-agent/blob/main/",
    "Elidia-Technology/elidia-agent/raw/main/",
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
            if path.stat().st_size > MAX_SCAN_BYTES:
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


@pytest.mark.timeout(180)  # overrides the global --timeout=30; reads ~4600 files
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
    # The GitHub browser spellings are the same defect as the raw URL.
    assert _broken_urls_in(
        "https://github.com/Elidia-Technology/elidia-agent/tree/main/optional-mcps"
    )
    assert _broken_urls_in(
        "https://github.com/Elidia-Technology/elidia-agent/blob/main/cli-config.yaml.example"
    )
    assert not _broken_urls_in(
        "https://github.com/Elidia-Technology/elidia-agent/tree/master/optional-mcps"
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


# ---------------------------------------------------------------------------
# Published container image
# ---------------------------------------------------------------------------
# ``.github/workflows/docker-publish.yml`` builds the image and pushes it to
# GHCR under this repository's own namespace.  Every reference used to name
# ``aiutils/elidia-agent`` — a Docker Hub repository that was never created
# (the Hub API answers 404), so ``docker pull`` failed for every reader of the
# docs, the ``elidia update`` hint inside the container and the Windows
# compose file.  The image name is spelled out in user-facing copy in many
# places, so it is guarded like the branch name above.
PUBLISHED_IMAGE = "ghcr.io/elidia-technology/elidia-agent"

# Trees that emit or document the image name but sit outside the install-copy
# scan above.
IMAGE_SCAN_EXTRA = ("tools", "docker", "tests", ".github")
IMAGE_SCAN_SUFFIXES = SCAN_SUFFIXES
# This file spells the dead references on purpose (mutation samples below).
IMAGE_SCAN_SKIP = {"tests/tools/test_shipped_branch_references.py"}

# ``<registry>/<owner>/elidia-agent``.  Only these registries are recognised;
# a bare host match would also catch documentation URLs such as
# ``github.com/Elidia-Technology/elidia-agent``, which are repositories.
_KNOWN_REGISTRIES = (
    "ghcr.io",
    "docker.io",
    "registry.hub.docker.com",
    "quay.io",
    "gcr.io",
    "mcr.microsoft.com",
)
_REGISTRY_IMAGE_RE = re.compile(
    r"(?<![A-Za-z0-9.-])(?:" + "|".join(re.escape(r) for r in _KNOWN_REGISTRIES) + r")"
    r"/[A-Za-z0-9_.-]+/elidia-agent(?![A-Za-z0-9_.-])"
)
# A bare ``<owner>/elidia-agent`` token that is not the tail of a longer path
# (``raw.githubusercontent.com/Elidia-Technology/elidia-agent/...`` is a URL).
_BARE_IMAGE_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])([A-Za-z0-9_.-]+)/elidia-agent(?![A-Za-z0-9_./-])"
)
# The repository owner is a legitimate bare token — it names the GitHub repo,
# not an image.
REPO_OWNER_TOKENS = {"Elidia-Technology", "elidia-technology"}
# A Docker Hub page for this image can only 404: the repo was never created.
_DEAD_HUB_URL_RE = re.compile(
    r"hub\.docker\.com/r/[A-Za-z0-9_.-]+/elidia-agent(?![A-Za-z0-9_.-])"
)


def _image_files() -> list[Path]:
    """Every shipped file that may name the container image."""
    files: list[Path] = []
    seen: set[Path] = set()
    candidates = list(_scanned_files())
    for rel in IMAGE_SCAN_EXTRA:
        base = ROOT / rel
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if not path.is_file() or path.suffix not in IMAGE_SCAN_SUFFIXES:
                continue
            if SKIP_PARTS & set(path.parts):
                continue
            if path.stat().st_size > MAX_SCAN_BYTES:
                continue
            candidates.append(path)
    candidates.extend(sorted(ROOT.glob("docker-compose*.yml")))
    for path in candidates:
        if path in seen:
            continue
        seen.add(path)
        if str(path.relative_to(ROOT)) in IMAGE_SCAN_SKIP:
            continue
        files.append(path)
    return files


# A bare ``<owner>/elidia-agent`` token only means "image" inside a container
# command (the docs write ``docker run -it --rm \\`` across several lines) or on
# a line that names an image field.  Filesystem paths
# (``$ELIDIA_HOME/elidia-agent``), skill ids (``autonomous-ai-agents/elidia-agent``)
# and Nix flake refs look identical otherwise.
_IMAGE_CONTEXT_RE = re.compile(r"\b(?:docker|image|images|from)\b", re.IGNORECASE)
_DOCKER_COMMAND_RE = re.compile(
    r"\b(?:docker|podman)\s+(?:run|pull|push|create|build|compose)\b", re.IGNORECASE
)


def _command_spans(text: str) -> list[str]:
    """Return each docker/podman command joined with its ``\\`` continuations."""
    lines = text.splitlines()
    spans: list[str] = []
    i = 0
    while i < len(lines):
        if _DOCKER_COMMAND_RE.search(lines[i]):
            start = i
            while lines[i].rstrip().endswith("\\") and i + 1 < len(lines):
                i += 1
            spans.append("\n".join(lines[start : i + 1]))
        i += 1
    return spans


def _bad_image_refs_in(text: str) -> list[str]:
    """Return the image references in ``text`` that nobody could pull."""
    bad = [m.group(0) for m in _REGISTRY_IMAGE_RE.finditer(text) if m.group(0) != PUBLISHED_IMAGE]
    contexts = _command_spans(text)
    contexts += [line for line in text.splitlines() if _IMAGE_CONTEXT_RE.search(line)]
    for context in contexts:
        bad.extend(
            m.group(0) for m in _BARE_IMAGE_RE.finditer(context) if m.group(1) not in REPO_OWNER_TOKENS
        )
    bad.extend(m.group(0) for m in _DEAD_HUB_URL_RE.finditer(text))
    return bad


@pytest.mark.timeout(180)  # overrides the global --timeout=30; reads ~4600 files
def test_no_shipped_file_names_an_unpublished_image():
    """Docs, CLI hints, compose files and CI must all name the real image."""
    offenders = {}
    for path in _image_files():
        hits = _bad_image_refs_in(path.read_text(encoding="utf-8", errors="ignore"))
        if hits:
            offenders[str(path.relative_to(ROOT))] = sorted(set(hits))
    assert offenders == {}, (
        f"These files reference an image that is not published at "
        f"{PUBLISHED_IMAGE}, so `docker pull` fails for the reader: {offenders}"
    )


def test_the_publish_workflow_pushes_to_the_guarded_image():
    """The workflow must derive the GHCR path it is guarded on.

    The image is resolved in bash because GHCR paths are lowercase while
    ``github.repository`` keeps the owner's capitalisation; a workflow that
    hardcoded a path instead would drift from ``PUBLISHED_IMAGE``.
    """
    text = (WORKFLOWS / "docker-publish.yml").read_text(encoding="utf-8")
    assert "DOCKERHUB_" not in text, (
        "docker-publish.yml still reads Docker Hub credentials, which this "
        "repository does not have — the job fails at login."
    )
    assert text.count('ref=ghcr.io/${GITHUB_REPOSITORY,,}"') == 3, (
        "each build job must resolve the image reference from the repository"
    )
    assert text.count("registry: ghcr.io") == 4, (
        "every push job must log in to ghcr.io"
    )
    assert PUBLISHED_IMAGE.endswith("/elidia-agent")
    assert PUBLISHED_IMAGE.split("/")[0] == "ghcr.io"


def test_the_image_guard_detects_the_defects_it_sweeps():
    """Mutation check for the image sweep above."""
    assert _bad_image_refs_in("docker pull aiutils/elidia-agent:latest")
    # The docs' multi-line form: the image sits on a continuation line that
    # never names docker itself.
    assert _bad_image_refs_in(
        "docker run -it --rm \\\n  -v ~/.elidia:/opt/data \\\n  aiutils/elidia-agent setup\n"
    )
    assert _bad_image_refs_in("image: ghcr.io/aiutils/elidia-agent:latest")
    assert _bad_image_refs_in("FROM docker.io/aiutils/elidia-agent:latest")
    assert _bad_image_refs_in(
        "tags at https://hub.docker.com/r/aiutils/elidia-agent/tags"
    )
    # Legitimate spellings.
    assert not _bad_image_refs_in(f"docker pull {PUBLISHED_IMAGE}:latest")
    assert not _bad_image_refs_in(f"FROM {PUBLISHED_IMAGE}:latest")
    assert not _bad_image_refs_in(
        "https://github.com/Elidia-Technology/elidia-agent/pkgs/container/elidia-agent"
    )
    assert not _bad_image_refs_in(
        "https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/master/scripts/install.sh"
    )
    assert not _bad_image_refs_in("if: github.repository == 'Elidia-Technology/elidia-agent'")
    assert not _bad_image_refs_in('run: echo "ref=ghcr.io/${GITHUB_REPOSITORY,,}"')
    # Not image references, even though they carry the same token: a filesystem
    # path, a skill id and a Nix flake ref.
    assert not _bad_image_refs_in(
        "Existing installs at $ELIDIA_HOME/elidia-agent are preserved in-place."
    )
    assert not _bad_image_refs_in('            "default/elidia-agent", "default/.worktrees",')
    assert not _bad_image_refs_in("nix run github:AiUtils/elidia-agent -- setup")
    assert not _bad_image_refs_in("| `autonomous-ai-agents/elidia-agent` |")


# ---------------------------------------------------------------------------
# Retired GitHub organisation in shipped copy
# ---------------------------------------------------------------------------
# The project moved from ``AiUtils/elidia-agent`` to
# ``Elidia-Technology/elidia-agent``. The old path answers 404, so a Nix flake
# ref (``nix run github:AiUtils/elidia-agent``), a ``gh --repo`` flag or a
# clone URL that names it fails for the reader. The single legitimate home for
# the old spelling is the ``OFFICIAL_REPO_URLS`` compatibility set in
# ``elidia_cli/main.py``: clones made before the rename still carry it as
# ``origin`` and must keep being recognised as official, not as third-party
# forks.
# ``.`` stays outside the excluded set so the ``git@github.com:...elidia-agent.git``
# clone URLs (the form the compatibility aliases take) are still caught; a
# longer repository name such as ``elidia-agent-megascience-sft1`` is not.
LEGACY_REPO_RE = re.compile(r"(?<![A-Za-z0-9_.-])AiUtils/elidia-agent(?![-A-Za-z0-9_])")
LEGACY_ALLOWLIST_FILE = "elidia_cli/main.py"
LEGACY_ALIAS_BLOCK = "OFFICIAL_REPO_URLS = {"
# This file spells the dead path on purpose (mutation samples below).
LEGACY_SCAN_SKIP = {"tests/tools/test_shipped_branch_references.py"}
LEGACY_SCAN_SUFFIXES = SCAN_SUFFIXES | {".nix", ".toml", ".cfg", ".ini"}


def _legacy_files() -> list[Path]:
    """Every shipped file that may carry the retired organisation's path.

    Wider than ``_scanned_files``: ``optional-skills/`` and the tests ship copy
    that names the repository too, and both carried stale references.
    """
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in LEGACY_SCAN_SUFFIXES:
            continue
        if SKIP_PARTS & set(path.parts):
            continue
        if str(path.relative_to(ROOT)) in LEGACY_SCAN_SKIP:
            continue
        try:
            if path.stat().st_size > MAX_SCAN_BYTES:
                continue
        except OSError:
            continue
        files.append(path)
    return files


def _without_official_url_block(text: str) -> str:
    """Drop main.py's compatibility-alias literal, keeping everything else."""
    start = text.find(LEGACY_ALIAS_BLOCK)
    if start == -1:
        return text
    end = text.find("\n}", start)
    if end == -1:
        return text
    return text[:start] + text[end + 2 :]


def _legacy_refs_in(text: str) -> list[str]:
    return LEGACY_REPO_RE.findall(text)


@pytest.mark.timeout(180)  # overrides the global --timeout=30; reads ~5000 files
def test_no_shipped_file_names_the_retired_github_org():
    """No shipped file may point at ``AiUtils/elidia-agent`` (404 today)."""
    offenders = {}
    for path in _legacy_files():
        text = path.read_text(encoding="utf-8", errors="ignore")
        if str(path.relative_to(ROOT)) == LEGACY_ALLOWLIST_FILE:
            text = _without_official_url_block(text)
        hits = _legacy_refs_in(text)
        if hits:
            offenders[str(path.relative_to(ROOT))] = len(hits)
    assert offenders == {}, (
        "These files still name AiUtils/elidia-agent, which 404s on GitHub; use "
        f"'Elidia-Technology/elidia-agent' instead: {offenders}"
    )


def test_the_legacy_org_guard_detects_the_defects_it_sweeps():
    """Mutation check for the sweep above — a mistyped pattern must not pass."""
    assert _legacy_refs_in("nix run github:AiUtils/elidia-agent -- setup")
    assert _legacy_refs_in("nix profile install github:AiUtils/elidia-agent#full")
    assert _legacy_refs_in("git clone git@github.com:AiUtils/elidia-agent.git")
    assert _legacy_refs_in("gh issue list --repo AiUtils/elidia-agent")
    assert _legacy_refs_in("This means you may miss updates from AiUtils/elidia-agent.")
    # A different repository that merely shares the prefix is not this defect
    # (scripts/sample_and_compress.py names such a dataset on purpose).
    assert not _legacy_refs_in('"AiUtils/elidia-agent-megascience-sft1",')
    # The compatibility aliases in main.py are deliberate and must survive.
    main_text = (ROOT / LEGACY_ALLOWLIST_FILE).read_text(encoding="utf-8")
    assert _legacy_refs_in(main_text), (
        "elidia_cli/main.py must keep the pre-rename aliases in OFFICIAL_REPO_URLS, "
        "or installs whose origin predates the rename stop being recognised as official"
    )
    assert not _legacy_refs_in(_without_official_url_block(main_text)), (
        "main.py names the retired path outside OFFICIAL_REPO_URLS"
    )
