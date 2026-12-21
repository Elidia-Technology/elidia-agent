"""Tests for elidia_cli/skill_catalogue.py — prerequisites and recommendations."""

import json
from pathlib import Path
from unittest.mock import patch

import pytest

import tools.skills_tool as skills_tool
from elidia_cli import skill_catalogue


def _write_skill(skills_root: Path, name: str, extra_frontmatter: str = "", *, category: str = "demo") -> Path:
    skill_dir = skills_root / category / name
    skill_dir.mkdir(parents=True, exist_ok=True)
    (skill_dir / "SKILL.md").write_text(
        "---\n"
        f"name: {name}\n"
        f"description: Description for {name}.\n"
        f"{extra_frontmatter}"
        "---\n\n# {name}\n\nBody line.\n".replace("{name}", name),
        encoding="utf-8",
    )
    return skill_dir


def _frontmatter(extra: str) -> dict:
    return skills_tool._parse_frontmatter(
        "---\nname: demo\ndescription: d\n" + extra + "---\n\nBody\n"
    )[0]


@pytest.fixture
def isolated_skills(tmp_path, monkeypatch):
    skills_root = tmp_path / "skills"
    skills_root.mkdir()
    monkeypatch.setattr(skills_tool, "SKILLS_DIR", skills_root)
    monkeypatch.setattr("agent.skill_utils.get_external_skills_dirs", lambda: [])
    return skills_root


class TestSkillRequirements:
    def test_ready_when_nothing_is_declared(self, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})

        req = skill_catalogue.skill_requirements(_frontmatter(""), home=Path("/nonexistent"))

        assert req["status"] == "ready"
        assert req["missing"] == []

    def test_missing_env_var_is_setup_needed_and_carries_help(self, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})
        monkeypatch.delenv("DEMO_API_KEY", raising=False)
        frontmatter = _frontmatter(
            "required_environment_variables:\n"
            "  - name: DEMO_API_KEY\n"
            "    prompt: Enter the demo key\n"
            "    provider_url: https://example.invalid/keys\n"
        )

        req = skill_catalogue.skill_requirements(frontmatter, home=Path("/nonexistent"))

        assert req["status"] == "setup_needed"
        assert req["missing"] == [
            {"kind": "env_var", "name": "DEMO_API_KEY", "help": "https://example.invalid/keys"}
        ]

    def test_present_env_var_from_the_profile_env_file_is_ready(self, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {"DEMO_API_KEY": "set"})
        frontmatter = _frontmatter("prerequisites:\n  env_vars: [DEMO_API_KEY]\n")

        req = skill_catalogue.skill_requirements(frontmatter, home=Path("/nonexistent"))

        assert req["status"] == "ready"
        assert req["env_vars"] == [
            {"name": "DEMO_API_KEY", "optional": False, "present": True, "help": ""}
        ]

    def test_optional_env_var_never_blocks_readiness(self, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})
        monkeypatch.delenv("OPTIONAL_KEY", raising=False)
        frontmatter = _frontmatter(
            "required_environment_variables:\n  - name: OPTIONAL_KEY\n    optional: true\n"
        )

        req = skill_catalogue.skill_requirements(frontmatter, home=Path("/nonexistent"))

        assert req["status"] == "ready"
        assert req["env_vars"][0]["optional"] is True

    def test_missing_command_is_reported(self, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})
        frontmatter = _frontmatter("prerequisites:\n  commands: [definitely-not-a-real-cmd]\n")
        with patch.object(skill_catalogue.shutil, "which", return_value=None):
            req = skill_catalogue.skill_requirements(frontmatter, home=Path("/nonexistent"))

        assert req["status"] == "setup_needed"
        assert req["missing"] == [
            {"kind": "command", "name": "definitely-not-a-real-cmd", "help": ""}
        ]

    def test_credential_file_presence_is_checked_inside_the_home(self, monkeypatch, tmp_path):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})
        home = tmp_path / "home"
        home.mkdir()
        (home / "token.json").write_text("{}", encoding="utf-8")
        frontmatter = _frontmatter(
            "required_credential_files:\n"
            "  - path: token.json\n"
            "    description: OAuth token\n"
            "  - path: missing.json\n"
            "    description: Second token\n"
        )

        req = skill_catalogue.skill_requirements(frontmatter, home=home)

        assert [row["present"] for row in req["credential_files"]] == [True, False]
        assert req["missing"] == [
            {"kind": "credential_file", "name": "missing.json", "help": "Second token"}
        ]

    def test_credential_paths_cannot_escape_the_home(self, monkeypatch, tmp_path):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})
        home = tmp_path / "home"
        home.mkdir()
        outside = tmp_path / "outside.json"
        outside.write_text("secret", encoding="utf-8")
        frontmatter = _frontmatter(
            "required_credential_files:\n"
            "  - path: ../outside.json\n"
            f"  - path: {outside}\n"
        )

        req = skill_catalogue.skill_requirements(frontmatter, home=home)

        # Both declarations are invalid even though the files exist: the
        # loader would reject them, so the catalogue must not call them present.
        assert [row["present"] for row in req["credential_files"]] == [False, False]


class TestBuildSkillCatalogue:
    def test_rows_carry_source_version_tags_and_recommendations(self, isolated_skills, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})
        monkeypatch.setattr(skill_catalogue, "get_elidia_home", lambda: isolated_skills.parent)
        _write_skill(
            isolated_skills,
            "linear",
            "version: 2.1.0\nmetadata:\n  elidia:\n    tags: [project, tracker]\n",
        )

        rows = skill_catalogue.build_skill_catalogue(
            {"agent": {"personalities": {"bookkeeper_custom": {"skills": ["linear"]}}}}
        )

        assert [row["name"] for row in rows] == ["linear"]
        row = rows[0]
        assert row["category"] == "demo"
        assert row["version"] == "2.1.0"
        assert row["tags"] == ["project", "tracker"]
        assert row["source"] == "local"
        assert row["requirements"]["status"] == "ready"
        recommended = {entry["name"]: entry["title"] for entry in row["recommended_by"]}
        assert recommended["bookkeeper_custom"] == "Bookkeeper Custom"
        # Built-in personas recommend it too; the field merges both sources.
        assert "project_manager" in recommended

    def test_disabled_skills_stay_listed_but_marked_disabled(self, isolated_skills, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})
        monkeypatch.setattr(skill_catalogue, "get_elidia_home", lambda: isolated_skills.parent)
        _write_skill(isolated_skills, "active-skill")
        _write_skill(isolated_skills, "disabled-skill")

        rows = skill_catalogue.build_skill_catalogue({"skills": {"disabled": ["disabled-skill"]}})

        assert [(row["name"], row["enabled"]) for row in rows] == [
            ("active-skill", True),
            ("disabled-skill", False),
        ]

    def test_a_name_collision_resolves_like_the_agent_path(self, isolated_skills, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {})
        monkeypatch.setattr(skill_catalogue, "get_elidia_home", lambda: isolated_skills.parent)
        _write_skill(isolated_skills, "duplicate", category="alpha")
        _write_skill(isolated_skills, "duplicate", category="beta")

        rows = skill_catalogue.build_skill_catalogue({})

        assert len(rows) == 1
        assert rows[0]["category"] == "alpha"

    def test_secret_values_never_appear_in_the_catalogue(self, isolated_skills, monkeypatch):
        monkeypatch.setattr(skill_catalogue, "_env_snapshot", lambda: {"DEMO_API_KEY": "super-secret-value"})
        monkeypatch.setattr(skill_catalogue, "get_elidia_home", lambda: isolated_skills.parent)
        monkeypatch.setenv("DEMO_API_KEY", "super-secret-value")
        _write_skill(
            isolated_skills,
            "secretive",
            "required_environment_variables:\n  - name: DEMO_API_KEY\n",
        )

        rows = skill_catalogue.build_skill_catalogue({})

        assert "super-secret-value" not in json.dumps(rows)
        assert rows[0]["requirements"]["status"] == "ready"
