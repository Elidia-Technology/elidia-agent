"""Persona / skill / MCP marketplace: access check and unified catalogue.

The marketplace is one place in the desktop app where the three catalogues are
discovered together. Installing from it is an entitlement: it requires a
Developer API key that the AiUtils DC API itself accepts. The check is done
against the real API (``GET /v1/account``) rather than by reading the key's
shape, so a revoked or mistyped key is reported as rejected, and an outage is
reported as an outage — never as a rejected key.

Nothing here stores or returns the key. The cache is keyed by a short SHA-256
fingerprint of the key, so replacing the key invalidates it naturally.

The catalogue is composed from sources that already exist — the persona
package, the installed-skill catalogue and the ``optional-mcps/`` manifests.
No remote marketplace service is invented: remote skill discovery keeps using
``tools.skills_hub`` through the existing search endpoint.
"""

from __future__ import annotations

import hashlib
import logging
import threading
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

# A successful check is stable for five minutes; a rejection is retried after
# one, and an outage after half a minute — long enough that a UI polling the
# marketplace cannot turn into a hammer, short enough that fixing the key or
# the network is picked up quickly.
CACHE_TTL_SECONDS = {"valid": 300, "invalid": 60, "throttled": 30, "unreachable": 30, "no_key": 30, "no_sdk": 60}

_CACHE: Dict[str, Dict[str, Any]] = {}
_CACHE_LOCK = threading.Lock()


class MarketplaceAccessError(Exception):
    """Raised when a marketplace action needs a key the DC API did not accept.

    ``state`` is the same access dict :func:`verify_access` returns, so an
    endpoint can hand the client the reason without re-checking.
    """

    def __init__(self, state: Dict[str, Any]):
        self.state = state
        super().__init__(state.get("message") or "Marketplace access requires a valid AiUtils API key.")


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _fingerprint(key: str) -> str:
    return hashlib.sha256(key.encode("utf-8")).hexdigest()[:12]


def _state(status: str, message: str, *, account: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return {
        "status": status,
        "message": message,
        "checked_at": _now_iso(),
        "account": account,
    }


def verify_access(force: bool = False) -> Dict[str, Any]:
    """Check whether the configured key is accepted by the AiUtils DC API.

    Returns ``{status, message, checked_at, account}`` where ``status`` is one
    of ``valid`` / ``invalid`` / ``throttled`` / ``unreachable`` / ``no_key`` /
    ``no_sdk``. Only ``valid`` grants marketplace installs. Network-bound —
    callers on an event loop should run it in a thread.
    """
    logger.debug("Entered into marketplace.verify_access: force=%s", force)

    from tools import aiutils_client

    key = aiutils_client.api_key()
    if not key:
        return _state(
            "no_key",
            "No AiUtils Developer API key is set. Add one in Settings → Keys to use the marketplace.",
        )

    fingerprint = _fingerprint(key)
    now = time.time()

    with _CACHE_LOCK:
        cached = _CACHE.get(fingerprint)

    if cached and not force:
        age = now - float(cached.get("_at") or 0)
        if age < CACHE_TTL_SECONDS.get(cached["status"], 30):
            return {k: v for k, v in cached.items() if not k.startswith("_")}

    if not aiutils_client.check_aiutils_requirements():
        return _store(fingerprint, _state("no_sdk", "The AiUtils SDK is not installed on this machine."))

    try:
        client = aiutils_client.get_client()
    except Exception as exc:  # key vanished between the two calls, or SDK broke
        logger.debug("marketplace: client construction failed: %s", type(exc).__name__)
        return _store(
            fingerprint,
            _state("no_sdk", "The AiUtils SDK could not be loaded on this machine."),
        )

    try:
        account = client.account.me()
    except Exception as exc:
        return _store(fingerprint, _classify_error(exc))
    finally:
        try:
            client.close()
        except Exception:
            pass

    summary = {
        "id": str(account.get("id") or ""),
        "display_name": account.get("display_name"),
        "account_type": account.get("account_type"),
    }
    return _store(
        fingerprint,
        _state("valid", "Connected to AiUtils.", account=summary),
    )


def _classify_error(exc: Exception) -> Dict[str, Any]:
    """Map a failed ``/v1/account`` call to a status without leaking its body.

    A 403 body on the gateway carries whatever the gateway chose to put there;
    the SDK's ``ForbiddenError`` message includes it verbatim, so the messages
    here are written by us and only the status code is passed through.
    """
    name = type(exc).__name__
    status_code = getattr(exc, "status_code", None)

    if name in ("AuthenticationError", "ForbiddenError"):
        code = 401 if name == "AuthenticationError" else 403
        return _state(
            "invalid",
            f"The AiUtils Developer API rejected this key ({code}). Replace it in Settings → Keys.",
        )

    if name == "RateLimitError":
        return _state(
            "throttled",
            "AiUtils is rate-limiting key checks right now. Try again in a minute.",
        )

    if name in ("ProviderError",) or (isinstance(status_code, int) and status_code >= 500):
        return _state("unreachable", "The AiUtils Developer API is temporarily unavailable.")

    if isinstance(status_code, int):
        # A 404 here means the configured base URL does not serve /v1/account,
        # which is a configuration problem rather than a rejected key.
        return _state(
            "unreachable",
            f"The AiUtils Developer API answered {status_code} for the account check. "
            "Check the base URL in Settings → Keys.",
        )

    logger.debug("marketplace: access check failed with %s", name)
    return _state("unreachable", "Could not reach the AiUtils Developer API.")


def _store(fingerprint: str, state: Dict[str, Any]) -> Dict[str, Any]:
    with _CACHE_LOCK:
        _CACHE.clear()  # one key at a time: a stale entry can only confuse
        _CACHE[fingerprint] = {**state, "_at": time.time()}
    return state


def require_access() -> Dict[str, Any]:
    """Return the access state, raising when it does not grant installs."""
    state = verify_access()
    if state.get("status") != "valid":
        raise MarketplaceAccessError(state)
    return state


def catalogue(config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """The unified marketplace catalogue, built from what is on this machine.

    Personas are the built-in + user catalogue; skills are the installed
    library with real readiness; ``optional_skills`` are the official skills
    shipped with Elidia that install on demand; MCP entries are the
    ``optional-mcps/`` manifests. Remote discovery is deliberately absent — it
    already exists as the hub search endpoint, and this catalogue must not
    imply content that has not been fetched.
    """
    logger.debug("Entered into marketplace.catalogue")

    from elidia_cli.config import load_config

    config = config if isinstance(config, dict) else load_config()

    personas = _persona_rows(config)
    skills = _skill_rows(config)
    optional_skills = _optional_skill_rows({row["name"] for row in skills})
    mcp = _mcp_rows()

    return {
        "generated_at": _now_iso(),
        "counts": {
            "personas": len(personas),
            "skills": len(skills),
            "skills_optional": len(optional_skills),
            "skills_setup_needed": sum(1 for row in skills if row["state"] == "setup_needed"),
            "mcp": len(mcp),
            "mcp_available": sum(1 for row in mcp if not row["installed"]),
        },
        "personas": personas,
        "skills": skills,
        "optional_skills": optional_skills,
        "mcp": mcp,
        "sources": {
            "personas": "Built-in professional personas and your own custom ones",
            "skills": "Skills installed on this machine, checked against their prerequisites",
            "mcp": "The optional-mcps manifests shipped with Elidia",
        },
    }


def _persona_rows(config: Dict[str, Any]) -> List[Dict[str, Any]]:
    from elidia_cli.personas import persona_catalogue

    user_personalities = (config.get("agent") or {}).get("personalities") or {}
    selected = str((config.get("display") or {}).get("personality") or "")

    try:
        installed = _installed_skill_names()
    except Exception:
        installed = set()

    rows: List[Dict[str, Any]] = []
    for entry in persona_catalogue(user_personalities):
        wanted = [str(name) for name in (entry.get("skills") or [])]
        rows.append(
            {
                "name": str(entry.get("name") or ""),
                "title": str(entry.get("title") or entry.get("name") or ""),
                "category": str(entry.get("category") or "general"),
                "description": str(entry.get("description") or ""),
                "builtin": bool(entry.get("builtin")),
                "selected": str(entry.get("name") or "") == selected,
                "skills_missing": [name for name in wanted if name not in installed],
            }
        )
    return rows


def _installed_skill_names() -> set:
    from tools.skills_tool import _find_all_skills

    return {str(skill.get("name")) for skill in _find_all_skills(skip_disabled=True)}


def _skill_rows(config: Dict[str, Any]) -> List[Dict[str, Any]]:
    from elidia_cli.skill_catalogue import build_skill_catalogue

    rows: List[Dict[str, Any]] = []
    for row in build_skill_catalogue(config):
        requirements = row.get("requirements") or {}
        rows.append(
            {
                "name": str(row.get("name") or ""),
                "description": str(row.get("description") or ""),
                "category": str(row.get("category") or "general"),
                "enabled": bool(row.get("enabled")),
                "version": str(row.get("version") or ""),
                "tags": list(row.get("tags") or []),
                "state": "setup_needed" if requirements.get("status") == "setup_needed" else "ready",
                "recommended_by": [str(rec.get("title") or rec.get("name") or "") for rec in row.get("recommended_by") or []],
            }
        )
    return rows


def _optional_skill_rows(installed_names: set) -> List[Dict[str, Any]]:
    """Official optional skills that are not installed on this machine yet."""
    from tools.skills_hub import OptionalSkillSource

    rows: List[Dict[str, Any]] = []
    seen: set = set()
    for meta in OptionalSkillSource()._scan_all():
        name = str(meta.name or "").strip()
        if not name or name in seen or name in installed_names:
            continue
        seen.add(name)
        rel_path = str(meta.path or "")
        rows.append(
            {
                "name": name,
                "category": rel_path.split("/", 1)[0] if "/" in rel_path else "general",
                "description": str(meta.description or ""),
                "identifier": str(meta.identifier or ""),
            }
        )
    rows.sort(key=lambda row: (row["category"], row["name"].lower()))
    return rows


def _mcp_rows() -> List[Dict[str, Any]]:
    from elidia_cli import mcp_catalog

    rows: List[Dict[str, Any]] = []
    for entry in mcp_catalog.list_catalog():
        auth = getattr(entry, "auth", None)
        rows.append(
            {
                "name": entry.name,
                "description": entry.description,
                "transport": entry.transport.type,
                "auth_type": getattr(auth, "type", "none"),
                "required_env": [
                    {"name": spec.name, "prompt": spec.prompt, "required": spec.required}
                    for spec in getattr(auth, "env", []) or []
                ],
                "installed": mcp_catalog.is_installed(entry.name),
                "enabled": mcp_catalog.is_enabled(entry.name),
                "needs_install": entry.install is not None,
            }
        )
    rows.sort(key=lambda row: (row["installed"], row["name"]))
    return rows
