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
