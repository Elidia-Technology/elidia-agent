"""Tests for the ACP Registry version-lockstep bump in scripts/release.py.

The official ACP Registry manifest must match ``pyproject.toml`` exactly —
``tests/acp/test_registry_manifest.py`` enforces this at lint time, and the
upstream registry CI rejects ``@latest`` / floating pins. The release script
is the single place that bumps the manifest in lockstep with pyproject; if
that bump ever silently breaks, weekly releases fail the manifest test
until someone hand-edits the JSON.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest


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
    monkeypatch.setattr(
        module, "ACP_REGISTRY_MANIFEST", tmp_root / "acp_registry" / "agent.json"
    )
    return module


def _write_manifest(root: Path, version: str) -> None:
    manifest_dir = root / "acp_registry"
    manifest_dir.mkdir(parents=True)
    (manifest_dir / "agent.json").write_text(
        json.dumps(
            {
                "id": "elidia-agent",
                "name": "Elidia Agent",
                "version": version,
                "description": "test",
                "distribution": {
                    "uvx": {
                        "package": f"elidia-agent-cli[acp]=={version}",
                        "args": ["elidia-acp"],
                    }
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def test_update_acp_registry_versions_bumps_manifest_and_pin(monkeypatch, tmp_path):
    _write_manifest(tmp_path, "0.13.0")
    module = _load_release_module(monkeypatch, tmp_path)

    module._update_acp_registry_versions("0.14.0")

    manifest = json.loads(
        (tmp_path / "acp_registry" / "agent.json").read_text(encoding="utf-8")
    )
    assert manifest["version"] == "0.14.0"
    assert manifest["distribution"]["uvx"]["package"] == "elidia-agent-cli[acp]==0.14.0"
    # args stay untouched so we don't accidentally rewrite them.
    assert manifest["distribution"]["uvx"]["args"] == ["elidia-acp"]


def test_update_acp_registry_versions_is_silent_when_manifest_missing(
    monkeypatch, tmp_path
):
    """Older release branches predate the ACP Registry asset — must no-op."""
    module = _load_release_module(monkeypatch, tmp_path)

    # No fixture written; function should not raise.
    module._update_acp_registry_versions("0.14.0")


def test_update_version_files_bumps_manifest_alongside_pyproject(
    monkeypatch, tmp_path
):
    """End-to-end: update_version_files() is the function release.py actually
    calls, so it must drive the manifest bump too."""
    _write_manifest(tmp_path, "0.13.0")
    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname = "elidia-agent"\nversion = "0.13.0"\n', encoding="utf-8"
    )
    version_dir = tmp_path / "elidia_cli"
    version_dir.mkdir()
    (version_dir / "__init__.py").write_text(
        '__version__ = "0.13.0"\n__release_date__ = "2026-05-14"\n',
        encoding="utf-8",
    )

    module = _load_release_module(monkeypatch, tmp_path)
    monkeypatch.setattr(module, "VERSION_FILE", version_dir / "__init__.py")
    monkeypatch.setattr(module, "PYPROJECT_FILE", tmp_path / "pyproject.toml")

    module.update_version_files("0.14.0", "2026-05-21")

    pyproject_text = (tmp_path / "pyproject.toml").read_text(encoding="utf-8")
    assert 'version = "0.14.0"' in pyproject_text

    manifest = json.loads(
        (tmp_path / "acp_registry" / "agent.json").read_text(encoding="utf-8")
    )
    assert manifest["version"] == "0.14.0"
    assert manifest["distribution"]["uvx"]["package"] == "elidia-agent-cli[acp]==0.14.0"


def test_manifest_bump_keeps_the_published_distribution_name(monkeypatch, tmp_path):
    """The pin must keep naming the distribution the registry publishes.

    The bump once hardcoded ``elidia-agent[acp]==`` — a different distribution
    from the ``elidia-agent-cli`` the manifest ships — which would have pointed
    every ACP editor's launcher at a package that does not exist. Only the
    ``==<version>`` tail may change.
    """
    _write_manifest(tmp_path, "0.13.0")
    manifest_path = tmp_path / "acp_registry" / "agent.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["distribution"]["uvx"]["package"] = "some-other-dist[acp]==0.13.0"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    module = _load_release_module(monkeypatch, tmp_path)
    module._update_acp_registry_versions("0.14.0")

    bumped = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert bumped["distribution"]["uvx"]["package"] == "some-other-dist[acp]==0.14.0"


def test_manifest_bump_leaves_compact_arrays_alone(monkeypatch, tmp_path):
    """Re-serialising the manifest rewrote hand-maintained formatting; the
    bump is textual now, so compact arrays survive untouched."""
    manifest_dir = tmp_path / "acp_registry"
    manifest_dir.mkdir(parents=True)
    (manifest_dir / "agent.json").write_text(
        '{\n'
        '  "id": "elidia-agent",\n'
        '  "version": "0.13.0",\n'
        '  "authors": ["AiUtils"],\n'
        '  "distribution": {\n'
        '    "uvx": {\n'
        '      "package": "elidia-agent-cli[acp]==0.13.0",\n'
        '      "args": ["elidia-acp"]\n'
        '    }\n'
        '  }\n'
        '}\n',
        encoding="utf-8",
    )

    module = _load_release_module(monkeypatch, tmp_path)
    module._update_acp_registry_versions("0.14.0")

    text = (manifest_dir / "agent.json").read_text(encoding="utf-8")
    assert '"version": "0.14.0"' in text
    assert '"package": "elidia-agent-cli[acp]==0.14.0"' in text
    assert '"authors": ["AiUtils"]' in text
    assert '"args": ["elidia-acp"]' in text


def _write_variant_tree(root: Path, version: str) -> None:
    """Lay out the JS/Rust variants + lockfiles the way the repo has them.

    ``dependencies`` carries a ``^3.0.4`` pin on purpose: the bump must move the
    package's own version and leave dependency ranges alone.
    """
    js = {
        "package.json": "elidia-agent",
        "apps/desktop/package.json": "elidia",
        "apps/vscode/package.json": "elidia-agent-vscode",
        "apps/mobile/package.json": "elidia-agent-mobile",
        "apps/bootstrap-installer/package.json": "@elidia/bootstrap-installer",
        "apps/mobile/src-tauri/tauri.conf.json": "app",
        "apps/bootstrap-installer/src-tauri/tauri.conf.json": "app",
    }
    for relative, name in js.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(
                {
                    "name": name,
                    "version": version,
                    "dependencies": {"@types/hast": "^3.0.4"},
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    for relative in (
        "apps/mobile/src-tauri/Cargo.toml",
        "apps/bootstrap-installer/src-tauri/Cargo.toml",
    ):
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f'[package]\nname = "x"\nversion = "{version}"\nedition = "2021"\n',
            encoding="utf-8",
        )

    members = {
        "": "elidia-agent",
        "apps/bootstrap-installer": "@elidia/bootstrap-installer",
        "apps/desktop": "elidia",
        "apps/mobile": "elidia-agent-mobile",
        "apps/vscode": "elidia-agent-vscode",
    }
    lock = {
        "name": "elidia-agent",
        "version": version,
        "packages": {
            member: {"name": name, "version": version}
            for member, name in members.items()
        },
    }
    (root / "package-lock.json").write_text(
        json.dumps(lock, indent=2) + "\n", encoding="utf-8"
    )

    cargo_lock = root / "apps" / "mobile" / "src-tauri" / "Cargo.lock"
    cargo_lock.write_text(
        "[[package]]\n"
        'name = "elidia-agent-mobile"\n'
        f'version = "{version}"\n'
        'dependencies = [\n]\n',
        encoding="utf-8",
    )


def test_bump_variant_versions_moves_every_variant_and_lockfile(monkeypatch, tmp_path):
    """A release must leave every variant naming the same version.

    ``tests/elidia_cli/test_version_consistency.py`` enforces that the desktop,
    the VS Code extension and the ACP registry entry match pyproject — so a bump
    that stopped at pyproject made the release commit fail its own suite.
    """
    _write_variant_tree(tmp_path, "3.0.4")
    module = _load_release_module(monkeypatch, tmp_path)

    module._bump_variant_versions("3.0.5")

    for relative in module._VARIANT_JSON_MANIFESTS:
        data = json.loads((tmp_path / relative).read_text(encoding="utf-8"))
        assert data["version"] == "3.0.5", relative
        assert data["dependencies"]["@types/hast"] == "^3.0.4", relative
    for relative in module._VARIANT_CARGO_MANIFESTS:
        assert 'version = "3.0.5"' in (tmp_path / relative).read_text(encoding="utf-8")

    lock = json.loads((tmp_path / "package-lock.json").read_text(encoding="utf-8"))
    for member in module._LOCK_WORKSPACE_MEMBERS:
        assert lock["packages"][member]["version"] == "3.0.5", member
    assert lock["version"] == "3.0.5"

    cargo_lock = (tmp_path / "apps/mobile/src-tauri/Cargo.lock").read_text(
        encoding="utf-8"
    )
    assert 'name = "elidia-agent-mobile"\nversion = "3.0.5"' in cargo_lock


def test_bump_variant_versions_fails_loudly_on_a_missing_lock_entry(monkeypatch, tmp_path):
    """A lockfile whose layout changed must abort the release.

    Half-bumping is worse than not releasing: the tag would carry manifests that
    disagree, which is the drift this guard exists to prevent.
    """
    (tmp_path / "package-lock.json").write_text(
        '{\n  "version": "3.0.4",\n  "packages": {}\n}\n', encoding="utf-8"
    )
    module = _load_release_module(monkeypatch, tmp_path)

    with pytest.raises(RuntimeError, match="workspace entry"):
        module._bump_variant_versions("3.0.5")


_TAG_LISTING = "v3.0.4\nv3.0.3\nv2026.8.26\nv2.0.10\n"


def test_get_last_tag_separates_the_calver_and_semver_lines(monkeypatch, tmp_path):
    """Both families match ``v*.*.*``, so the glob alone cannot tell them apart.

    Picking the CalVer tag as the previous release would build the changelog
    range from months ago instead of from the last semver release.
    """
    module = _load_release_module(monkeypatch, tmp_path)
    monkeypatch.setattr(module, "git", lambda *args, **kwargs: _TAG_LISTING)

    assert module.get_last_tag("semver") == "v3.0.4"
    assert module.get_last_tag("calver") == "v2026.8.26"
    with pytest.raises(ValueError):
        module.get_last_tag("unknown")


def test_resolve_release_tag_uses_semver_for_a_bump(monkeypatch, tmp_path):
    module = _load_release_module(monkeypatch, tmp_path)
    monkeypatch.setattr(
        module, "tag_exists", lambda tag: pytest.fail(f"unexpected tag_exists({tag})")
    )

    tag, date, family = module.resolve_release_tag("patch", "3.0.6", "2026.12.25")

    assert (tag, date, family) == ("v3.0.6", "2026.12.25", "semver")


def test_resolve_release_tag_tags_a_prepared_untagged_version(monkeypatch, tmp_path):
    """The tree is bumped first and released afterwards; the release must tag
    the version the tree advertises, not a CalVer tag PyPI never sees."""
    module = _load_release_module(monkeypatch, tmp_path)
    monkeypatch.setattr(module, "tag_exists", lambda tag: False)
    monkeypatch.setattr(
        module,
        "next_available_tag",
        lambda base: pytest.fail(f"CalVer path used for an untagged {base}"),
    )

    tag, date, family = module.resolve_release_tag(None, "3.0.5", "2026.12.25")

    assert (tag, date, family) == ("v3.0.5", "2026.12.25", "semver")


def test_resolve_release_tag_falls_back_to_calver_when_already_tagged(
    monkeypatch, tmp_path
):
    """A weekly run on an already-released version stays on the CalVer line."""
    module = _load_release_module(monkeypatch, tmp_path)
    monkeypatch.setattr(module, "tag_exists", lambda tag: tag == "v3.0.5")
    monkeypatch.setattr(
        module, "next_available_tag", lambda base: (base, base.removeprefix("v"))
    )

    tag, date, family = module.resolve_release_tag(None, "3.0.5", "2026.12.25")

    assert (tag, date, family) == ("v2026.12.25", "2026.12.25", "calver")

