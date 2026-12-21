"""Unified run plan: one resolver for persona, skills, MCP and provider.

Before this module, four independent surfaces decided what an agent run would
actually use:

* the persona overlay was resolved inside ``tui_gateway.server._make_agent``
  from ``agent.system_prompt`` / ``display.personality``;
* preloaded skills were parsed from ``ELIDIA_TUI_SKILLS`` and expanded there;
* MCP servers and toolsets were resolved by ``_load_enabled_toolsets`` (env,
  plugin discovery, ``platform_toolsets`` and MCP enabled flags);
* the provider, model, api mode and auxiliary model were resolved by
  ``_resolve_startup_runtime`` + ``resolve_runtime_provider``.

Each was correct on its own, but nothing could answer the question a user
actually has — *what will this run use?* — and a surface that displayed one
piece (the persona picker, the model picker, the MCP list) could disagree with
what the agent did.

``resolve_plan`` answers that question from the same primitives the gateway
uses, in one pass. It returns a plain dict so the CLI, the gateway and the web
API share one shape. The gateway now builds its agent *from* the plan, so the
plan cannot describe something the run does not do.

Secrets
-------
The plan never contains an API key, an auth header or a raw base URL. The
runtime credentials (``resolve_runtime_provider``) are carried under the
private ``_runtime`` key for the gateway to hand to ``AIAgent``, and
``public_plan`` strips every underscore-prefixed key plus ``api_key`` — the web
endpoint serialises only the public view. Only the hostname is reported, which
is enough to tell "api.openai.com" from "token.sensenova.ai" without exposing
anything a URL could carry.

Warnings are honest statements of gaps (unknown persona, missing skill,
provider without credentials), never guesses about network state.
"""

from __future__ import annotations

import logging
import os
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

PERSONA_NONE_VALUES = frozenset({"", "none", "default", "neutral"})


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


# ---------------------------------------------------------------------------
# Persona
# ---------------------------------------------------------------------------


def prompt_text(value: Any) -> str:
    """Normalise a config prompt value from YAML before it reaches the agent.

    A string is stripped; a list (the gateway historically accepted one) is
    joined line by line; anything else is stringified. This lived in the
    gateway; it is here so the plan and the agent normalise identically.
    """
    logger.debug("Entered into prompt_text: type=%s", type(value).__name__)
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, list):
        return "\n".join(str(item).strip() for item in value if str(item).strip())
    return str(value).strip()


def render_persona_prompt(value: Any) -> str:
    """Render one persona entry to the text the agent receives.

    A dict contributes ``system_prompt`` plus optional ``Tone:``/``Style:``
    lines (the shipped tone presets and the built-in professional personas both
    use this); a bare string is its own prompt.
    """
    logger.debug("Entered into render_persona_prompt: type=%s", type(value).__name__)
    if isinstance(value, dict):
        parts = [value.get("system_prompt", "")]
        if value.get("tone"):
            parts.append(f'Tone: {value["tone"]}')
        if value.get("style"):
            parts.append(f'Style: {value["style"]}')
        return "\n".join(p for p in parts if p)
    return str(value)


def _user_personalities(config: Dict[str, Any]) -> Dict[str, Any]:
    agent_cfg = config.get("agent") if isinstance(config, dict) else None
    raw = agent_cfg.get("personalities") if isinstance(agent_cfg, dict) else None
    return raw if isinstance(raw, dict) else {}


def _shipped_personalities() -> Dict[str, Any]:
    """The tone presets that live in ``cli.py``'s in-memory defaults.

    They are never written to the user's config file, so a resolver that reads
    ``agent.personalities`` from the loaded config alone does not see them.
    That is how ``display.personality: pirate`` stopped applying while
    ``/personality pirate`` kept working.
    """
    try:
        from cli import load_cli_config

        raw = (load_cli_config().get("agent") or {}).get("personalities")
        if isinstance(raw, dict):
            return dict(raw)
    except Exception:
        logger.debug("cli.load_cli_config unavailable for the persona catalogue")

    try:
        from elidia_cli.config import load_config as _load_full_cfg

        raw = (_load_full_cfg().get("agent") or {}).get("personalities")
        if isinstance(raw, dict):
            return dict(raw)
    except Exception:
        logger.debug("elidia_cli.config.load_config unavailable for the persona catalogue")

    return {}


def _merge_persona_map(shipped: Dict[str, Any], user_map: Dict[str, Any]) -> Dict[str, Any]:
    """Built-in catalogue overlaid with the shipped presets, then the user's own."""
    overlay = {**shipped, **user_map}
    try:
        from elidia_cli.personas import merge_personalities
    except Exception:
        logger.warning("Persona catalogue unavailable; resolving from config only")
        return overlay
    return merge_personalities(overlay)


def available_personalities(config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Every persona name the CLI, the gateway and the dashboard agree exists.

    Precedence, lowest to highest: the built-in professional catalogue, the
    shipped tone presets (``cli.py`` defaults), then the user's own
    ``agent.personalities`` entries. Sharing one resolver is what keeps
    ``/personality pirate`` and ``display.personality: pirate`` from disagreeing
    about whether ``pirate`` exists.
    """
    logger.debug("Entered into available_personalities")

    return _merge_persona_map(_shipped_personalities(), _user_personalities(config or {}))


def resolve_persona(config: Dict[str, Any]) -> Dict[str, Any]:
    """Which persona overlay this run applies, and where it comes from.

    Mirrors ``tui_gateway.server._make_agent`` exactly: an explicit
    ``agent.system_prompt`` wins; otherwise ``display.personality`` names an
    entry in the map :func:`available_personalities` resolves — the same map the
    gateway's ``/personality`` validation uses. An unknown name is reported as
    ``none`` with a warning rather than guessed at.

    ``source`` is ``config_prompt`` / ``user`` / ``builtin`` / ``tone`` /
    ``none``. ``tone`` marks a shipped tone preset (a bare string) — including
    the case where that preset shadows a professional built-in of the same
    name, which is reported separately as a warning.
    """
    logger.debug("Entered into resolve_persona")

    agent_cfg = config.get("agent") if isinstance(config, dict) else None
    explicit_prompt = ""
    if isinstance(agent_cfg, dict):
        explicit_prompt = prompt_text(agent_cfg.get("system_prompt", ""))

    display_cfg = config.get("display") if isinstance(config, dict) else None
    requested = ""
    if isinstance(display_cfg, dict):
        requested = str(display_cfg.get("personality", "") or "").strip().lower()

    user_map = _user_personalities(config)
    shipped = _shipped_personalities()
    result: Dict[str, Any] = {
        "requested": requested,
        "resolved": "",
        "title": "",
        "category": "",
        "source": "none",
        "applied": False,
        "prompt": "",
    }

    if explicit_prompt:
        result["source"] = "config_prompt"
        result["applied"] = True
        result["prompt"] = explicit_prompt
        return result

    if requested in PERSONA_NONE_VALUES:
        return result

    available = _merge_persona_map(shipped, user_map)

    spec = available.get(requested)
    if spec is None:
        return result

    if requested in user_map:
        source = "tone" if isinstance(user_map[requested], str) else "user"
    elif requested in shipped:
        # A preset that ships in cli.py but not in the professional catalogue —
        # reporting it as "builtin" would name a persona the catalogue has no
        # entry for.
        source = "tone"
    else:
        source = "builtin"

    title = ""
    category = ""
    if isinstance(spec, dict):
        title = str(spec.get("title") or "")
        category = str(spec.get("category") or "")

    result.update(
        {
            "resolved": requested,
            "title": title or requested.replace("_", " ").title(),
            "category": category,
            "source": source,
            "applied": True,
            "prompt": render_persona_prompt(spec),
        }
    )
    return result


# ---------------------------------------------------------------------------
# Skills
# ---------------------------------------------------------------------------


def parse_preloaded_skill_env(raw: Optional[str] = None) -> List[str]:
    """Identifiers from ``ELIDIA_TUI_SKILLS`` (comma-separated, deduplicated)."""
    value = os.environ.get("ELIDIA_TUI_SKILLS", "") if raw is None else raw
    names: List[str] = []
    seen: set = set()
    for item in str(value or "").replace("\n", ",").split(","):
        name = item.strip()
        if name and name not in seen:
            seen.add(name)
            names.append(name)
    return names


def _persona_skill_names(persona: Dict[str, Any], config: Dict[str, Any]) -> List[str]:
    """Skills the resolved persona names as recommendations."""
    name = persona.get("resolved")
    if not name:
        return []
    try:
        from elidia_cli.personas import merge_personalities

        spec = merge_personalities(_user_personalities(config)).get(name)
    except Exception:
        return []
    if not isinstance(spec, dict):
        return []
    skills = spec.get("skills") or []
    return [str(item).strip() for item in skills if str(item).strip()]


def resolve_skills(
    config: Dict[str, Any],
    persona: Dict[str, Any],
    *,
    startup_skills: Optional[List[str]] = None,
    task_id: Optional[str] = None,
    bump_usage: bool = True,
) -> Dict[str, Any]:
    """Preloaded skills, persona recommendations and truthful counts.

    The preloaded prompt is built here, once — the gateway consumes this plan
    rather than calling ``build_preloaded_skills_prompt`` again, so a skill is
    not loaded twice and usage is not bumped twice. Missing identifiers are
    reported, not silently dropped. ``bump_usage=False`` is for read-only
    callers (the dashboard view), which must not record a use.
    """
    logger.debug("Entered into resolve_skills: persona=%s", persona.get("resolved"))

    identifiers = (
        list(startup_skills) if startup_skills is not None else parse_preloaded_skill_env()
    )

    prompt = ""
    loaded: List[str] = []
    missing: List[str] = []
    if identifiers:
        from agent.skill_commands import build_preloaded_skills_prompt

        prompt, loaded, missing = build_preloaded_skills_prompt(
            identifiers, task_id=task_id, bump_usage=bump_usage
        )

    preloaded_rows = [{"identifier": name, "status": "loaded"} for name in loaded]
    preloaded_rows += [{"identifier": name, "status": "missing"} for name in missing]

    catalogue: List[Dict[str, Any]] = []
    try:
        from elidia_cli.skill_catalogue import build_skill_catalogue

        catalogue = build_skill_catalogue(config)
    except Exception as exc:
        logger.warning("Skill catalogue unavailable while building the run plan (%s)", type(exc).__name__)

    by_name = {row["name"]: row for row in catalogue}
    recommended: List[Dict[str, Any]] = []
    for skill_name in _persona_skill_names(persona, config):
        row = by_name.get(skill_name)
        if row is None:
            recommended.append(
                {
                    "name": skill_name,
                    "installed": False,
                    "enabled": False,
                    "status": "not_installed",
                    "missing_count": 0,
                }
            )
            continue
        requirements = row.get("requirements") or {}
        recommended.append(
            {
                "name": skill_name,
                "installed": True,
                "enabled": bool(row.get("enabled")),
                "status": str(requirements.get("status") or "ready"),
                "missing_count": len(requirements.get("missing") or []),
            }
        )

    return {
        "preloaded": preloaded_rows,
        "persona_recommended": recommended,
        "installed_count": len(catalogue),
        "ready_count": sum(
            1
            for row in catalogue
            if (row.get("requirements") or {}).get("status") == "ready"
        ),
        "setup_needed_count": sum(
            1
            for row in catalogue
            if (row.get("requirements") or {}).get("status") == "setup_needed"
        ),
        "disabled_count": sum(1 for row in catalogue if not row.get("enabled")),
        "prompt": prompt,
    }


# ---------------------------------------------------------------------------
# MCP servers and toolsets
# ---------------------------------------------------------------------------


def resolve_mcp(config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Configured MCP servers split by their enabled flag.

    Read from the raw config so a disabled server is reported as disabled
    rather than vanishing; the agent-facing toolset list is resolved
    separately by :func:`resolve_toolsets`.
    """
    logger.debug("Entered into resolve_mcp")

    cfg = config
    if cfg is None:
        try:
            from elidia_cli.config import read_raw_config

            cfg = read_raw_config()
        except Exception as exc:
            # A YAML parse error echoes the offending line, which can hold an
            # env var or a token; the type alone is enough to diagnose it.
            logger.warning("Could not read the MCP configuration (%s)", type(exc).__name__)
            cfg = {}

    servers = cfg.get("mcp_servers") if isinstance(cfg, dict) else None
    if not isinstance(servers, dict):
        servers = {}

    try:
        from elidia_cli.tools_config import _parse_enabled_flag
    except Exception:
        _parse_enabled_flag = None  # noqa: N806 — fall back to a plain truthiness check

    enabled: List[str] = []
    disabled: List[str] = []
    for name, server_cfg in servers.items():
        if not isinstance(server_cfg, dict):
            continue
        flag = server_cfg.get("enabled", True)
        if _parse_enabled_flag is not None:
            is_enabled = _parse_enabled_flag(flag, default=True)
        else:
            is_enabled = bool(flag) if isinstance(flag, bool) else True
        (enabled if is_enabled else disabled).append(str(name))

    return {
        "configured": len(enabled) + len(disabled),
        "enabled": sorted(enabled),
        "disabled": sorted(disabled),
    }


def resolve_toolsets(cfg: Optional[Dict[str, Any]] = None, *, notify: bool = False) -> Optional[List[str]]:
    """Toolsets the agent will be built with (``None`` means every toolset).

    This is the gateway's historical resolver, moved here so the plan and the
    agent cannot disagree. Order of precedence: ``ELIDIA_TUI_TOOLSETS`` (valid
    built-in, plugin and enabled-MCP names only) → configured CLI platform
    toolsets with default MCP servers included → every toolset.

    ``notify`` keeps the original stderr notices for the gateway; a web request
    passes ``False`` because it has nowhere to show them.
    """
    logger.debug("Entered into resolve_toolsets: notify=%s", notify)

    def _notice(message: str) -> None:
        if notify:
            import sys

            print(message, file=sys.stderr, flush=True)

    explicit = [
        item.strip()
        for item in os.environ.get("ELIDIA_TUI_TOOLSETS", "").split(",")
        if item.strip()
    ]
    fallback_notice = None

    try:
        from toolsets import validate_toolset
    except Exception:
        validate_toolset = None  # noqa: N806 — plugins/config still decide below

    if explicit and validate_toolset is not None:
        built_in = [name for name in explicit if validate_toolset(name)]
        unresolved = [name for name in explicit if name not in built_in]

        if unresolved:
            try:
                from elidia_cli.plugins import discover_plugins

                discover_plugins()
                plugin_valid = [name for name in unresolved if validate_toolset(name)]
            except Exception:
                plugin_valid = []

            if plugin_valid:
                built_in.extend(plugin_valid)
                unresolved = [name for name in unresolved if name not in plugin_valid]

        if any(name in {"all", "*"} for name in built_in):
            ignored = [name for name in explicit if name not in {"all", "*"}]
            if ignored:
                _notice(
                    "[tui] ELIDIA_TUI_TOOLSETS=all enables every toolset; "
                    f"ignoring additional entries: {', '.join(ignored)}"
                )
            return None

        if not unresolved:
            return built_in

        mcp_names: set = set()
        mcp_disabled: set = set()
        try:
            from elidia_cli.config import read_raw_config
            from elidia_cli.tools_config import _parse_enabled_flag

            raw_cfg = read_raw_config()
            mcp_servers = (
                raw_cfg.get("mcp_servers") if isinstance(raw_cfg.get("mcp_servers"), dict) else {}
            )
            for name, server_cfg in mcp_servers.items():
                if not isinstance(server_cfg, dict):
                    continue
                if _parse_enabled_flag(server_cfg.get("enabled", True), default=True):
                    mcp_names.add(str(name))
                else:
                    mcp_disabled.add(str(name))
        except Exception:
            mcp_names = set()
            mcp_disabled = set()

        mcp_valid = [name for name in unresolved if name in mcp_names]
        disabled = [name for name in unresolved if name in mcp_disabled]
        unknown = [name for name in unresolved if name not in mcp_names and name not in mcp_disabled]
        valid = built_in + mcp_valid

        if unknown:
            _notice(f"[tui] ignoring unknown ELIDIA_TUI_TOOLSETS entries: {', '.join(unknown)}")
        if disabled:
            _notice(
                "[tui] ignoring disabled MCP servers in ELIDIA_TUI_TOOLSETS "
                "(set enabled: true in config.yaml to use): "
                f"{', '.join(disabled)}"
            )

        if valid:
            return valid

        fallback_notice = "[tui] no valid ELIDIA_TUI_TOOLSETS entries; using configured CLI toolsets"

    try:
        from elidia_cli.config import load_config
        from elidia_cli.tools_config import _get_platform_tools

        config = cfg if cfg is not None else load_config()

        # Runtime toolset resolution must include default MCP servers so the
        # agent can actually call them. Passing ``False`` here is the
        # config-editing variant — used when we need to persist a toolset list
        # without baking in implicit MCP defaults.
        enabled = sorted(_get_platform_tools(config, "cli", include_default_mcp_servers=True))
        if fallback_notice is not None:
            _notice(fallback_notice)
        return enabled or None
    except Exception:
        if fallback_notice is not None:
            _notice(
                "[tui] no valid ELIDIA_TUI_TOOLSETS entries and configured CLI toolsets "
                "could not be loaded; enabling all toolsets"
            )
        return None


# ---------------------------------------------------------------------------
# Provider / model
# ---------------------------------------------------------------------------


def resolve_model(config: Optional[Dict[str, Any]] = None) -> str:
    """Main model: env override, then ``model.default``, then the shipped default."""
    logger.debug("Entered into resolve_model")

    env = (
        os.environ.get("ELIDIA_MODEL", "") or os.environ.get("ELIDIA_INFERENCE_MODEL", "")
    ).strip()
    if env:
        return env
    cfg = config if isinstance(config, dict) else {}
    model = cfg.get("model", "")
    if isinstance(model, dict):
        return str(model.get("default", "") or "").strip()
    if isinstance(model, str) and model:
        return model.strip()
    return "anthropic/claude-sonnet-4"


def resolve_startup_runtime(config: Optional[Dict[str, Any]] = None) -> tuple:
    """``(model, requested_provider)`` exactly as the gateway resolves startup.

    An explicit model in the environment may pin its own provider through the
    static catalogue; otherwise the configured provider (or ``auto``) is left
    for ``resolve_runtime_provider`` to interpret.
    """
    logger.debug("Entered into resolve_startup_runtime")

    cfg = config if isinstance(config, dict) else {}
    model = resolve_model(cfg)
    explicit_provider = os.environ.get("ELIDIA_TUI_PROVIDER", "").strip()
    if explicit_provider:
        return model, explicit_provider

    explicit_model = (
        os.environ.get("ELIDIA_MODEL", "") or os.environ.get("ELIDIA_INFERENCE_MODEL", "")
    ).strip()
    if not explicit_model:
        return model, None

    try:
        from elidia_cli.models import detect_static_provider_for_model

        model_cfg = cfg.get("model") or {}
        current_provider = (
            (
                str(model_cfg.get("provider") or "").strip().lower()
                if isinstance(model_cfg, dict)
                else ""
            )
            or os.environ.get("ELIDIA_INFERENCE_PROVIDER", "").strip().lower()
            or "auto"
        )
        detected = detect_static_provider_for_model(explicit_model, current_provider)
        if detected:
            provider, detected_model = detected
            return detected_model, provider
    except Exception:
        logger.debug("Static provider detection failed", exc_info=True)
    return model, None


def resolve_auxiliary(config: Optional[Dict[str, Any]] = None, provider: str = "") -> Dict[str, str]:
    """The auxiliary model used for compression and other side tasks.

    A configured ``auxiliary.compression.provider``/``model`` wins; otherwise
    the provider's own ``default_aux_model`` from its profile. Reported, not
    resolved against credentials — an aux call that cannot run is a warning at
    call time, not a claim the plan can make.
    """
    logger.debug("Entered into resolve_auxiliary: provider=%s", provider)

    cfg = config if isinstance(config, dict) else {}
    aux_cfg = cfg.get("auxiliary") if isinstance(cfg.get("auxiliary"), dict) else {}
    compression = aux_cfg.get("compression") if isinstance(aux_cfg.get("compression"), dict) else {}

    aux_provider = str(compression.get("provider") or "").strip().lower()
    aux_model = str(compression.get("model") or "").strip()

    if aux_provider in {"", "auto"}:
        aux_provider = provider or ""
    if not aux_model and aux_provider:
        try:
            from agent.auxiliary_client import _get_aux_model_for_provider

            aux_model = _get_aux_model_for_provider(aux_provider) or ""
        except Exception:
            logger.debug("Could not read the provider's default auxiliary model", exc_info=True)

    return {"provider": aux_provider, "model": aux_model, "task": "compression"}


def _provider_section(
    runtime: Optional[Dict[str, Any]],
    model: str,
    requested_provider: Optional[str],
    config: Dict[str, Any],
) -> Dict[str, Any]:
    runtime = runtime or {}
    provider = str(runtime.get("provider") or requested_provider or "")
    base_url = str(runtime.get("base_url") or "")

    host = ""
    if base_url:
        try:
            from utils import base_url_hostname

            host = base_url_hostname(base_url)
        except Exception:
            host = ""

    return {
        "provider": provider,
        "model": str(runtime.get("model") or model or ""),
        "api_mode": str(runtime.get("api_mode") or ""),
        "base_url_host": host,
        "source": str(runtime.get("source") or ""),
        "requested_provider": str(requested_provider or ""),
        "credential_present": bool(str(runtime.get("api_key") or "").strip()),
        "aux": resolve_auxiliary(config, provider),
    }


# ---------------------------------------------------------------------------
# The plan
# ---------------------------------------------------------------------------


def _warnings_for(
    persona: Dict[str, Any],
    skills: Dict[str, Any],
    provider: Dict[str, Any],
    config: Dict[str, Any],
) -> List[Dict[str, str]]:
    warnings: List[Dict[str, str]] = []

    requested = persona.get("requested") or ""
    if requested and not persona.get("applied") and persona.get("source") != "config_prompt":
        warnings.append(
            {
                "code": "unknown_persona",
                "message": (
                    f"`display.personality` names `{requested}`, which is not a known persona; "
                    "no persona overlay is applied."
                ),
            }
        )

    if persona.get("source") == "tone":
        user_map = _user_personalities(config)
        shipped = _shipped_personalities()
        try:
            from elidia_cli.personas import BUILTIN_PERSONALITIES
        except Exception:
            BUILTIN_PERSONALITIES = {}  # noqa: N806
        resolved = persona.get("resolved")
        from_shipped = resolved not in user_map and resolved in shipped
        if resolved in BUILTIN_PERSONALITIES and (
            isinstance(user_map.get(resolved), str) or from_shipped
        ):
            warnings.append(
                {
                    "code": "persona_shadows_builtin",
                    "message": (
                        f"The tone preset `{resolved}` replaces the "
                        "professional persona of the same name on this install; the tone "
                        "prompt is what the agent receives."
                    ),
                }
            )

    missing = [row["identifier"] for row in skills.get("preloaded") or [] if row["status"] == "missing"]
    if missing:
        warnings.append(
            {
                "code": "missing_skills",
                "message": f"Preloaded skill(s) not found: {', '.join(missing)}.",
            }
        )

    not_installed = [
        row["name"] for row in skills.get("persona_recommended") or [] if not row["installed"]
    ]
    if not_installed:
        warnings.append(
            {
                "code": "persona_skills_not_installed",
                "message": (
                    "The persona recommends skills that are not installed: "
                    f"{', '.join(not_installed)}."
                ),
            }
        )

    setup_needed = [
        row["name"]
        for row in skills.get("persona_recommended") or []
        if row["installed"] and row["status"] == "setup_needed"
    ]
    if setup_needed:
        warnings.append(
            {
                "code": "persona_skills_setup_needed",
                "message": (
                    "The persona recommends skills with unsatisfied requirements: "
                    f"{', '.join(setup_needed)}."
                ),
            }
        )

    if not provider.get("credential_present"):
        warnings.append(
            {
                "code": "no_provider_credentials",
                "message": (
                    "No credentials were resolved for the selected provider; the run cannot "
                    "reach a model until a key or login is configured."
                ),
            }
        )

    return warnings


def resolve_plan(
    config: Optional[Dict[str, Any]] = None,
    *,
    runtime: Optional[Dict[str, Any]] = None,
    startup_skills: Optional[List[str]] = None,
    task_id: Optional[str] = None,
    notify_toolsets: bool = False,
    bump_usage: bool = True,
) -> Dict[str, Any]:
    """Resolve the complete run plan in one pass.

    ``runtime`` may be supplied by a caller that has already resolved provider
    credentials (the gateway does, so it does not resolve them twice); when it
    is ``None`` the plan resolves them itself and records a failure as a
    warning plus ``provider.error`` rather than raising — a plan is useful
    precisely when something is misconfigured.

    The returned dict carries the internal pieces the gateway needs
    (``persona.prompt``, ``skills.prompt``, ``mcp.toolsets``, ``_runtime``).
    Pass it through :func:`public_plan` before serialising to a client.
    """
    logger.debug("Entered into resolve_plan: has_runtime=%s", runtime is not None)

    if config is None:
        try:
            from elidia_cli.config import load_config

            config = load_config()
        except Exception as exc:
            logger.warning("Could not load the configuration for the run plan (%s)", type(exc).__name__)
            config = {}

    persona = resolve_persona(config)
    skills = resolve_skills(
        config, persona, startup_skills=startup_skills, task_id=task_id, bump_usage=bump_usage
    )

    toolsets = resolve_toolsets(None, notify=notify_toolsets)
    mcp = resolve_mcp(config)
    mcp["toolsets"] = toolsets

    model, requested_provider = resolve_startup_runtime(config)
    provider_error = ""
    if runtime is None:
        try:
            from elidia_cli.runtime_provider import resolve_runtime_provider

            runtime = resolve_runtime_provider(
                requested=requested_provider,
                target_model=model or None,
            )
        except Exception as exc:
            # The exception text can carry a key or endpoint detail; report only
            # its type, which is enough to tell a missing key from a bad config.
            provider_error = type(exc).__name__
            runtime = {}
            # Deliberately no traceback: the message can embed a key or an
            # endpoint with credentials, and the type is what the client sees.
            logger.warning("Provider credentials could not be resolved for the run plan (%s)", provider_error)

    provider = _provider_section(runtime, model, requested_provider, config)
    if provider_error:
        provider["error"] = provider_error

    warnings = _warnings_for(persona, skills, provider, config)
    if provider_error:
        warnings.append(
            {
                "code": "provider_unresolved",
                "message": (
                    "Provider credentials could not be resolved "
                    f"({provider_error}); the run has no usable endpoint."
                ),
            }
        )

    return {
        "generated_at": _now_iso(),
        "persona": persona,
        "skills": skills,
        "mcp": mcp,
        "provider": provider,
        "warnings": warnings,
        "_runtime": dict(runtime or {}),
    }


def public_plan(plan: Dict[str, Any]) -> Dict[str, Any]:
    """The plan without secrets or internal pieces, safe to send to a client.

    Drops every underscore-prefixed key (``_runtime``), the persona and skill
    prompt text (a UI never needs to render them, and the persona prompt can be
    someone's private custom text) and any ``api_key`` that slipped into a
    nested dict.
    """
    logger.debug("Entered into public_plan")

    def _clean(value: Any) -> Any:
        if isinstance(value, dict):
            return {
                key: _clean(item)
                for key, item in value.items()
                if not key.startswith("_") and key not in {"api_key", "prompt"}
            }
        if isinstance(value, list):
            return [_clean(item) for item in value]
        return value

    return _clean(plan)
