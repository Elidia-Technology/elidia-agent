"""Where the bundled data trees resolve from in an installed distribution.

``locales/``, ``skills/``, ``optional-skills/`` and ``optional-mcps/`` are bare
data directories. Wheels from 3.0.2 on ship them inside the package
(``elidia_cli/_data/<name>``, staged by ``setup.py``'s ``build_py`` hook) so a
plain ``pip install`` writes only into site-packages and needs no write access
to the interpreter prefix.

Wheels <= 3.0.1 emitted the same trees as setuptools data-files, which install
into the interpreter *prefix*. On a system interpreter that prefix is
root/admin-owned, so the install died with ``Errno 13`` halfway through and left
a half-installed distribution (#4348). Those prefix locations stay in the
resolution order as a fallback so an already-installed older wheel keeps
finding its own trees.
"""

import sysconfig
from pathlib import Path

import pytest

import elidia_constants
from agent import i18n


@pytest.fixture()
def fake_install(tmp_path, monkeypatch):
    """Stand up a fake site-packages + interpreter prefix pair.

    Returns ``(site_packages, prefix)``. ``sysconfig.get_path`` is redirected so
    the real machine's prefix cannot leak into the assertions, and the module
    ``__file__`` values are moved into the fake site-packages.
    """
    site_packages = tmp_path / "site-packages"
    prefix = tmp_path / "prefix"
    (site_packages / "agent").mkdir(parents=True)
    prefix.mkdir()
    constants_file = site_packages / "elidia_constants.py"
    constants_file.write_text("", encoding="utf-8")
    i18n_file = site_packages / "agent" / "i18n.py"
    i18n_file.write_text("", encoding="utf-8")

    monkeypatch.setattr(elidia_constants, "__file__", str(constants_file))
    monkeypatch.setattr(i18n, "__file__", str(i18n_file))
    for var in (
        "ELIDIA_BUNDLED_LOCALES",
        "ELIDIA_BUNDLED_SKILLS",
        "ELIDIA_OPTIONAL_SKILLS",
        "ELIDIA_OPTIONAL_MCPS",
    ):
        monkeypatch.delenv(var, raising=False)

    real_get_path = sysconfig.get_path

    def fake_get_path(name, *args, **kwargs):
        if name == "data":
            return str(prefix)
        if name in ("purelib", "platlib"):
            return str(site_packages)
        return real_get_path(name, *args, **kwargs)

    # elidia_constants and agent.i18n both hold a reference to the same
    # sysconfig module object, so one patch covers both.
    monkeypatch.setattr(sysconfig, "get_path", fake_get_path)
    return site_packages, prefix


def _make_tree(root: Path, name: str) -> Path:
    tree = root / name
    tree.mkdir(parents=True)
    (tree / "placeholder.yaml").write_text("key: value\n", encoding="utf-8")
    return tree


def test_in_package_data_dir_wins_over_prefix(fake_install):
    """The 3.0.2+ layout (inside site-packages) beats the old prefix layout."""
    site_packages, prefix = fake_install
    packaged = _make_tree(site_packages / "elidia_cli" / "_data", "skills")
    _make_tree(prefix, "skills")

    assert elidia_constants._get_packaged_data_dir("skills") == packaged


def test_prefix_data_dir_still_used_for_wheels_before_3_0_2(fake_install):
    """A 3.0.1 install keeps resolving the trees it emitted as data-files."""
    site_packages, prefix = fake_install
    (site_packages / "elidia_cli" / "_data").mkdir(parents=True)
    legacy = _make_tree(prefix, "optional-skills")

    assert elidia_constants._get_packaged_data_dir("optional-skills") == legacy


def test_no_packaged_data_dir_when_neither_layout_exists(fake_install):
    """Source checkouts fall through to the caller's default, not to a ghost."""
    assert elidia_constants._get_packaged_data_dir("skills") is None


def test_bundled_skills_dir_prefers_in_package_tree(fake_install):
    site_packages, _prefix = fake_install
    packaged = _make_tree(site_packages / "elidia_cli" / "_data", "skills")

    assert elidia_constants.get_bundled_skills_dir(default=Path("/nope")) == packaged


def test_optional_mcps_dir_prefers_in_package_tree(fake_install):
    site_packages, _prefix = fake_install
    packaged = _make_tree(site_packages / "elidia_cli" / "_data", "optional-mcps")

    assert elidia_constants.get_optional_mcps_dir(default=Path("/nope")) == packaged


def test_locales_dir_prefers_in_package_catalog(fake_install):
    """i18n resolves the in-package catalog, not the prefix one."""
    site_packages, prefix = fake_install
    packaged = _make_tree(site_packages / "elidia_cli" / "_data", "locales")
    _make_tree(prefix, "locales")

    assert i18n._locales_dir() == packaged


def test_locales_dir_falls_back_to_prefix_for_wheels_before_3_0_2(fake_install):
    site_packages, prefix = fake_install
    (site_packages / "elidia_cli" / "_data").mkdir(parents=True)
    legacy = _make_tree(prefix, "locales")

    assert i18n._locales_dir() == legacy


def test_locales_env_override_beats_every_packaged_location(fake_install, tmp_path, monkeypatch):
    """Nix wrappers keep working: ELIDIA_BUNDLED_LOCALES is still first."""
    site_packages, _prefix = fake_install
    _make_tree(site_packages / "elidia_cli" / "_data", "locales")
    override = _make_tree(tmp_path / "sealed", "locales")
    monkeypatch.setenv("ELIDIA_BUNDLED_LOCALES", str(override))

    assert i18n._locales_dir() == override
