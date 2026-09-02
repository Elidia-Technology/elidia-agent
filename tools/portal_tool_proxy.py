"""
Portal Tool Proxy — redirect billed tool calls to the portal model API.

When the Hermes gateway runs in portal provider mode (``provider: portal``
in config.yaml), media-generation tools must be executed through the portal's
tool execution endpoint so the user's portal credits are charged.  Without
this proxy the gateway would call FAL/PiAPI directly using the shared API key
and the user would not be billed.

Called from ``agent_runtime_helpers.invoke_tool()`` — if this returns a
non-None result, that result is used directly and the normal tool handler
is skipped.
"""
from __future__ import annotations

import json
import logging
import os
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

_PROXIED_TOOLS = frozenset({
    "image_generate",
    "video_generate",
    "text_to_speech",
})

_PORTAL_BASE_URL = os.environ.get(
    "PORTAL_API_BASE_URL", "http://127.0.0.1:8000"
).rstrip("/")


def _is_portal_mode() -> bool:
    """Check if the gateway is running in portal provider mode."""
    logger.debug("Entered into _is_portal_mode")
    try:
        from elidia_cli.config import load_config
        cfg = load_config()
        model_cfg = cfg.get("model") if isinstance(cfg, dict) else None
        if isinstance(model_cfg, dict):
            return model_cfg.get("provider") == "portal"
    except Exception:
        pass
    return False


def _get_portal_user_id() -> Optional[str]:
    """Resolve the portal user ID from the session context."""
    try:
        from gateway.session_context import get_session_env
        uid = get_session_env("ELIDIA_SESSION_USER_ID", "")
        if uid:
            return str(uid)
    except ImportError:
        pass
    return None


def _get_gateway_token() -> Optional[str]:
    """Get the gateway auth token for portal API calls."""
    return os.environ.get("GATEWAY_INTERNAL_TOKEN") or os.environ.get(
        "HOSTED_GATEWAY_SHARED_SECRET"
    )


def _map_tool_name(gateway_name: str) -> Optional[str]:
    """Map gateway tool names to portal tool names."""
    mapping = {
        "image_generate": "generate_image",
        "video_generate": "generate_video",
        "text_to_speech": "generate_audio",
    }
    return mapping.get(gateway_name)


def _map_arguments(gateway_name: str, args: Dict[str, Any]) -> Dict[str, Any]:
    """Translate gateway tool arguments to portal tool arguments."""
    if gateway_name == "image_generate":
        return {
            "prompt": args.get("prompt", ""),
            "aspect_ratio": args.get("aspect_ratio", "square"),
            "quality": args.get("quality", "standard"),
        }
    elif gateway_name == "video_generate":
        return {
            "prompt": args.get("prompt", ""),
            "duration": args.get("duration", 5),
            "aspect_ratio": args.get("aspect_ratio", "16:9"),
            "quality": args.get("quality", "standard"),
        }
    elif gateway_name == "text_to_speech":
        return {
            "prompt": args.get("text") or args.get("prompt", ""),
            "audio_type": args.get("audio_type", "speech"),
            "quality": args.get("quality", "standard"),
        }
    return args


def _format_result(gateway_name: str, portal_result: Dict[str, Any]) -> str:
    """Convert portal API response to the format the agent expects."""
    if portal_result.get("status") == "error":
        return json.dumps({
            "success": False,
            "error": portal_result.get("error", "Tool execution failed"),
        }, indent=2)

    urls = portal_result.get("urls", [])

    if gateway_name == "image_generate":
        return json.dumps({
            "success": True,
            "image": urls[0] if urls else None,
        }, indent=2)
    elif gateway_name == "video_generate":
        return json.dumps({
            "success": True,
            "video": urls[0] if urls else None,
        }, indent=2)
    elif gateway_name == "text_to_speech":
        return json.dumps({
            "success": True,
            "audio": urls[0] if urls else None,
        }, indent=2)

    return json.dumps(portal_result, indent=2)


def maybe_proxy_tool(
    function_name: str,
    function_args: Dict[str, Any],
) -> Optional[str]:
    """Proxy a tool call to the portal if in portal mode.

    Returns the tool result string if proxied, or None if the tool
    should be executed locally.
    """
    if function_name not in _PROXIED_TOOLS:
        return None

    if not _is_portal_mode():
        return None

    user_id = _get_portal_user_id()
    if not user_id:
        logger.warning(
            "Portal tool proxy: no user_id available for %s, falling back to local",
            function_name,
        )
        return None

    portal_tool_name = _map_tool_name(function_name)
    if not portal_tool_name:
        return None

    gateway_token = _get_gateway_token()
    if not gateway_token:
        logger.warning(
            "Portal tool proxy: no gateway token for %s, falling back to local",
            function_name,
        )
        return None

    logger.info(
        "Portal tool proxy: routing %s → portal %s (user_id=%s)",
        function_name, portal_tool_name, user_id,
    )

    portal_args = _map_arguments(function_name, function_args)
    url = f"{_PORTAL_BASE_URL}/api/v1/agent-v2/v1/tools/execute"
    payload = {
        "tool_name": portal_tool_name,
        "arguments": portal_args,
        "user_id": int(user_id),
    }
    headers = {
        "Content-Type": "application/json",
        "X-Gateway-Token": gateway_token,
        "X-Portal-User-Id": str(user_id),
    }

    import httpx

    try:
        with httpx.Client(timeout=300.0) as client:
            resp = client.post(url, json=payload, headers=headers)

        if resp.status_code == 402:
            return json.dumps({
                "success": False,
                "error": "Insufficient portal credits. Please top up your balance.",
            }, indent=2)

        if resp.status_code != 200:
            logger.error(
                "Portal tool proxy failed: HTTP %s — %s",
                resp.status_code, resp.text[:300],
            )
            return None

        portal_result = resp.json()
        return _format_result(function_name, portal_result)

    except Exception as exc:
        logger.error(
            "Portal tool proxy error for %s: %s", function_name, exc,
            exc_info=True,
        )
        return None
