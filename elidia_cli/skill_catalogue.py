"""Read-only skill catalogue for the desktop and web surfaces.

The agent-facing ``tools.skills_tool`` lists a skill by name, description and
category.  That is all a model needs to decide whether to load one, but it is
not enough for a person deciding whether a skill will *work*: a skill may
declare environment variables, CLI commands or credential files, and nothing
in the plain listing says whether those exist on this machine.  A UI that
shows 97 skills without that information promises capability the install may
not have.

This module adds the honest part without changing the agent path:

* ``requirements`` — declared prerequisites and whether each is satisfied.
  Never captures or prints a secret value; only names and presence.
* ``recommended_by`` — the personas whose instructions name this skill, so a
  user can tell "install this because the Accountant persona expects it"
  apart from "this happens to be installed".
* ``source`` / ``version`` / ``tags`` — where the skill came from and what it
  is, straight from its frontmatter.

Everything here is read-only.  The skill tree is scanned with the same
``_iter_skill_manifests`` iterator the agent uses, so both surfaces always
agree on which skills exist and which one wins when two share a name.
"""

from __future__ import annotations

import logging
import os
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional

from elidia_constants import get_elidia_home

logger = logging.getLogger(__name__)


def _env_snapshot() -> Dict[str, str]:
    """Profile-scoped env vars from ``ELIDIA_HOME/.env`` (names and values)."""
    from tools.skills_tool import load_env

    return load_env()


def _credential_file_present(relative_path: str, home: Path) -> bool:
    """Whether a declared credential file exists where the loader will look.

    Mirrors ``tools.credential_files.register_credential_file``: the path is
    relative to ``ELIDIA_HOME``, absolute paths and traversal are rejected,
    and the file must be a real file after symlink resolution.
    """
    if not relative_path or os.path.isabs(relative_path):
        return False

    from tools.path_security import validate_within_dir

    target = home / relative_path
    if validate_within_dir(target, home):
        return False
    try:
        return target.is_file()
    except OSError:
        return False


def _credential_file_rows(frontmatter: Dict[str, Any], home: Path) -> List[Dict[str, Any]]:
    raw = frontmatter.get("required_credential_files") or []
    if not isinstance(raw, list):
        raw = []

    rows: List[Dict[str, Any]] = []
    for entry in raw:
        if isinstance(entry, str):
            relative_path, description = entry.strip(), ""
        elif isinstance(entry, dict):
            relative_path = str(entry.get("path") or entry.get("name") or "").strip()
            description = str(entry.get("description") or "").strip()
        else:
            continue
        if not relative_path:
            continue
        rows.append(
            {
                "path": relative_path,
                "description": description,
                "present": _credential_file_present(relative_path, home),
            }
        )
    return rows


def skill_requirements(
    frontmatter: Dict[str, Any],
    *,
    env_snapshot: Optional[Dict[str, str]] = None,
    home: Optional[Path] = None,
) -> Dict[str, Any]:
    """Declared prerequisites for one skill and whether each is satisfied.

    Uses the same normalisation ``skill_view`` applies (legacy
    ``prerequisites.env_vars`` are folded into required environment variables,
    ``setup.collect_secrets`` entries count as required) so the catalogue
    cannot claim a skill is ready when loading it would ask for a key.

    Returns ``status`` (``ready`` / ``setup_needed``), the per-item checks and
    a flat ``missing`` list for badges.  No secret value is ever read out.
    """
    from tools.skills_tool import (
        _collect_prerequisite_values,
        _get_required_environment_variables,
        _is_env_var_persisted,
    )

    if env_snapshot is None:
        env_snapshot = _env_snapshot()
    if home is None:
        home = get_elidia_home()

    legacy_env_vars, commands = _collect_prerequisite_values(frontmatter)
    required = _get_required_environment_variables(frontmatter, legacy_env_vars)

    env_rows: List[Dict[str, Any]] = []
    for entry in required:
        name = entry["name"]
        env_rows.append(
            {
                "name": name,
                "optional": bool(entry.get("optional")),
                "present": _is_env_var_persisted(name, env_snapshot),
                "help": entry.get("help") or "",
            }
        )

    command_rows = [
        {"name": command, "present": shutil.which(command) is not None}
        for command in commands
    ]

    credential_rows = _credential_file_rows(frontmatter, home)

    missing: List[Dict[str, str]] = []
    for row in env_rows:
        if not row["optional"] and not row["present"]:
            missing.append({"kind": "env_var", "name": row["name"], "help": row["help"]})
    for row in command_rows:
        if not row["present"]:
            missing.append({"kind": "command", "name": row["name"], "help": ""})
    for row in credential_rows:
        if not row["present"]:
            missing.append({"kind": "credential_file", "name": row["path"], "help": row["description"]})

    return {
        "status": "setup_needed" if missing else "ready",
        "env_vars": env_rows,
        "commands": command_rows,
        "credential_files": credential_rows,
        "missing": missing,
    }


def _skill_tags(frontmatter: Dict[str, Any]) -> List[str]:
    """Tags exactly as ``skill_view`` reports them (``metadata.elidia.tags``)."""
    from tools.skills_tool import _parse_tags

    metadata = frontmatter.get("metadata")
    elidia_meta = metadata.get("elidia") if isinstance(metadata, dict) else None
    if not isinstance(elidia_meta, dict):
        elidia_meta = {}
    return _parse_tags(elidia_meta.get("tags") or frontmatter.get("tags", ""))


def _persona_recommendations(config: Dict[str, Any]) -> Dict[str, List[Dict[str, str]]]:
    """Map skill name → personas that name it, from the built-in + user catalogue."""
    from elidia_cli.personas import persona_catalogue

    agent_cfg = config.get("agent") if isinstance(config, dict) else None
    user_personalities = agent_cfg.get("personalities") if isinstance(agent_cfg, dict) else None
    if not isinstance(user_personalities, dict):
        user_personalities = {}

    try:
        entries = persona_catalogue(user_personalities)
    except Exception:  # a malformed user persona must not break the skill list
        logger.warning("Could not build the persona catalogue for skill recommendations", exc_info=True)
        return {}

    recommendations: Dict[str, List[Dict[str, str]]] = {}
    for entry in entries:
        for skill_name in entry.get("skills") or []:
            key = str(skill_name).strip()
            if not key:
                continue
            recommendations.setdefault(key, []).append(
                {"name": entry["name"], "title": entry["title"]}
            )
    return recommendations


def _skill_source(skill_md: Path) -> str:
    from tools.skills_tool import SKILLS_DIR

    try:
        skill_md.relative_to(SKILLS_DIR)
    except ValueError:
        return "external"
    return "local"


def build_skill_catalogue(config: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
    """Installed skills enriched for a UI, sorted by category then name.

    Keeps the ``name`` / ``description`` / ``category`` / ``enabled`` keys the
    existing clients already read, so the extra fields are additive.
    """
    from tools.skills_tool import (
        _get_category_from_path,
        _iter_skill_manifests,
        _skill_description,
        _skill_name_from_manifest,
    )

    from elidia_cli.skills_config import get_disabled_skills

    config = config if isinstance(config, dict) else {}
    disabled = get_disabled_skills(config)
    env_snapshot = _env_snapshot()
    home = get_elidia_home()
    recommendations = _persona_recommendations(config)

    rows: List[Dict[str, Any]] = []
    seen_names: set = set()

    for skill_md, frontmatter, body in _iter_skill_manifests():
        name = _skill_name_from_manifest(skill_md, frontmatter)
        if name in seen_names:
            continue
        seen_names.add(name)

        rows.append(
            {
                "name": name,
                "description": _skill_description(frontmatter, body),
                "category": _get_category_from_path(skill_md),
                "enabled": name not in disabled,
                "version": str(frontmatter.get("version") or ""),
                "tags": _skill_tags(frontmatter),
                "source": _skill_source(skill_md),
                "requirements": skill_requirements(
                    frontmatter, env_snapshot=env_snapshot, home=home
                ),
                "recommended_by": recommendations.get(name, []),
            }
        )

    rows.sort(key=lambda row: (row["category"] or "", row["name"]))
    return rows
