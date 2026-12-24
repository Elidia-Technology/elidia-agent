"""Pruning rules for skill scans (``agent.skill_utils.is_excluded_skill_path``).

``EXCLUDED_SKILL_DIRS`` prunes dependency, virtualenv, VCS and cache
directories so a skill scan cannot wander into them. One of its entries is
``site-packages`` -- but wheels from 3.0.2 on ship the bundled trees *inside*
site-packages (``elidia_cli/_data/<tree>``, see setup.py) so that a plain
``pip install`` needs no write access to the interpreter prefix (#4348).

Those paths must be judged from the tree root, or the enclosing
``site-packages`` component prunes every packaged skill and the Skills Hub
indexes zero official skills. Pruning still applies below the tree root.
"""

from pathlib import Path

import pytest

from agent.skill_utils import is_excluded_skill_path

_SITE = Path("/venv/lib/python3.11/site-packages")


def test_packaged_data_tree_is_not_pruned_by_site_packages():
    path = _SITE / "elidia_cli" / "_data" / "skills" / "elidia-agent" / "SKILL.md"

    assert is_excluded_skill_path(path) is False


def test_packaged_optional_skill_is_not_pruned():
    path = (
        _SITE
        / "elidia_cli"
        / "_data"
        / "optional-skills"
        / "blockchain"
        / "evm"
        / "SKILL.md"
    )

    assert is_excluded_skill_path(path) is False


@pytest.mark.parametrize("nested", ["__pycache__", "node_modules", ".git", ".venv"])
def test_caches_below_the_packaged_tree_root_are_still_pruned(nested):
    path = _SITE / "elidia_cli" / "_data" / "skills" / nested / "SKILL.md"

    assert is_excluded_skill_path(path) is True


def test_dependency_dir_outside_the_packaged_trees_is_still_pruned():
    path = _SITE / "some_dependency" / "skills" / "SKILL.md"

    assert is_excluded_skill_path(path) is True


def test_venv_inside_a_user_skills_dir_is_still_pruned():
    path = Path("/home/u/.elidia/skills/mine/.venv/lib/SKILL.md")

    assert is_excluded_skill_path(path) is True


def test_marker_must_match_both_components():
    """``_data`` alone is not the packaged layout -- site-packages still prunes."""
    path = _SITE / "something" / "_data" / "skills" / "SKILL.md"

    assert is_excluded_skill_path(path) is True


def test_accepts_string_paths():
    packaged = str(
        _SITE / "elidia_cli" / "_data" / "optional-mcps" / "time" / "manifest.yaml"
    )

    assert is_excluded_skill_path(packaged) is False
    assert is_excluded_skill_path("/venv/site-packages/dep/x/SKILL.md") is True
