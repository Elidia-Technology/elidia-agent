"""Tests for the clean-tree guard in ``scripts/release.py --publish``.

``--publish`` builds the wheel and sdist in the working tree and attaches those
files to the GitHub release. Anything uncommitted at that point is packaged, so
the attached artifacts stop matching the commit that gets tagged — the release
ships code nobody reviewed. ``_release_build_blockers`` is the check that makes
the build input the tagged tree; it must see tracked edits and untracked files,
and must not trip on the script's own outputs (``dist/``, ``.release_notes.md``).
"""

from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=str(repo), capture_output=True, text=True, check=True
    )
    return result.stdout


def _load_release_module(monkeypatch, tmp_root: Path):
    """Import scripts/release.py with REPO_ROOT pinned to a temp tree."""
    spec = importlib.util.spec_from_file_location(
        "_release_under_test",
        Path(__file__).resolve().parents[2] / "scripts" / "release.py",
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "REPO_ROOT", tmp_root)
    return module


def _make_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    _git(repo, "config", "user.email", "release-test@example.com")
    _git(repo, "config", "user.name", "release test")
    (repo / "pyproject.toml").write_text("[project]\nname = 'x'\n", encoding="utf-8")
    (repo / "pkg").mkdir()
    (repo / "pkg" / "mod.py").write_text("VALUE = 1\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "init")
    return repo


def test_clean_tree_has_no_blockers(monkeypatch, tmp_path):
    repo = _make_repo(tmp_path)
    module = _load_release_module(monkeypatch, repo)

    assert module._release_build_blockers() == []


def test_modified_tracked_file_blocks(monkeypatch, tmp_path):
    repo = _make_repo(tmp_path)
    module = _load_release_module(monkeypatch, repo)
    (repo / "pkg" / "mod.py").write_text("VALUE = 2\n", encoding="utf-8")

    blockers = module._release_build_blockers()

    assert len(blockers) == 1
    assert "pkg/mod.py" in blockers[0]


def test_untracked_file_blocks(monkeypatch, tmp_path):
    repo = _make_repo(tmp_path)
    module = _load_release_module(monkeypatch, repo)
    (repo / "pkg" / "extra.py").write_text("NEW = True\n", encoding="utf-8")

    blockers = module._release_build_blockers()

    assert len(blockers) == 1
    assert "pkg/extra.py" in blockers[0]


def test_script_outputs_do_not_block(monkeypatch, tmp_path):
    """dist/ and .release_notes.md are produced by the run, not inputs to it."""
    repo = _make_repo(tmp_path)
    module = _load_release_module(monkeypatch, repo)
    (repo / "dist").mkdir()
    (repo / "dist" / "elidia_agent-3.0.5-py3-none-any.whl").write_bytes(b"x")
    (repo / ".release_notes.md").write_text("notes\n", encoding="utf-8")

    assert module._release_build_blockers() == []


def test_staged_change_blocks(monkeypatch, tmp_path):
    repo = _make_repo(tmp_path)
    module = _load_release_module(monkeypatch, repo)
    (repo / "pkg" / "mod.py").write_text("VALUE = 3\n", encoding="utf-8")
    _git(repo, "add", "pkg/mod.py")

    blockers = module._release_build_blockers()

    assert len(blockers) == 1
    assert blockers[0].startswith("M ")


def test_refuse_helper_reports_and_returns_true(monkeypatch, tmp_path, capsys):
    repo = _make_repo(tmp_path)
    module = _load_release_module(monkeypatch, repo)
    (repo / "pkg" / "mod.py").write_text("VALUE = 4\n", encoding="utf-8")

    assert module._refuse_if_tree_dirty("before the version bump") is True
    out = capsys.readouterr().out
    assert "Refusing to publish (before the version bump)" in out
    assert "pkg/mod.py" in out


def test_refuse_helper_is_silent_when_clean(monkeypatch, tmp_path, capsys):
    repo = _make_repo(tmp_path)
    module = _load_release_module(monkeypatch, repo)

    assert module._refuse_if_tree_dirty("before the version bump") is False
    assert capsys.readouterr().out == ""
