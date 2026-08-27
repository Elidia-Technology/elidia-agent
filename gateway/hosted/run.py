"""Runnable entry point for the hosted multi-tenant gateway.

Composes the Portal OAuth router, the process-per-tenant supervisor, and the
HTTP/SSE proxy into one aiohttp service that nginx can front as ``/agent-v2``.
A single process; per-tenant ``api_server.py`` backends are spawned on demand
by the supervisor (see ``supervisor.py``).

Run::

    python -m gateway.hosted

Configuration (environment only — no secrets in code):

* ``HOSTED_GATEWAY_JWKS_URL``    (required) Portal OAuth JWKS URL
* ``HOSTED_GATEWAY_AUDIENCE``    (required) expected JWT ``aud`` claim
* ``HOSTED_GATEWAY_ISSUER``      (optional) expected JWT ``iss`` (empty = skip)
* ``HOSTED_GATEWAY_SCOPE``       (optional) required scope (default ``agent_dashboard:access``)
* ``HOSTED_GATEWAY_HOST``        (optional) bind host (default ``127.0.0.1``)
* ``HOSTED_GATEWAY_PORT``        (optional) bind port (default ``47000``)
* ``HOSTED_GATEWAY_TENANTS_DIR`` (optional) tenant-home root (default ``<ELIDIA_HOME>/hosted-tenants``)
* ``HOSTED_GATEWAY_BACKEND_PORT_MIN`` / ``_MAX`` (optional) per-tenant backend port range
* ``API_SERVER_MODEL_NAME``      (optional) model name passed to each backend
* ``HOSTED_GATEWAY_PROVISION_URL``  (optional) internal provision endpoint; enables
  per-tenant aiutils key provisioning (developer-wallet billing, plan §6.4)
* ``PROVISION_INTERNAL_TOKEN``      (optional) the ``X-Provision-Token`` secret for
  that endpoint; must be set iff ``HOSTED_GATEWAY_PROVISION_URL`` is set
"""

from __future__ import annotations

import logging
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping, Optional

from aiohttp import web

from gateway.hosted.provisioning import KeyProvisioner, ProvisionerConfig
from gateway.hosted.router import JwtConfig, TenantResolver
from gateway.hosted.server import create_gateway_app
from gateway.hosted.supervisor import Supervisor, SupervisorConfig

logger = logging.getLogger(__name__)

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 47000
DEFAULT_SCOPE = "agent_dashboard:access"
DEFAULT_BACKEND_PORT_MIN = 48000
DEFAULT_BACKEND_PORT_MAX = 49000
DEFAULT_TENANTS_SUBDIR = "hosted-tenants"


@dataclass
class HostedGatewayConfig:
    """Resolved runtime configuration for the hosted gateway."""

    jwks_url: str
    audience: str
    tenants_dir: Path
    issuer: str = ""
    scope: str = DEFAULT_SCOPE
    host: str = DEFAULT_HOST
    port: int = DEFAULT_PORT
    backend_port_range: tuple = (DEFAULT_BACKEND_PORT_MIN, DEFAULT_BACKEND_PORT_MAX)
    model_name: str = ""
    provision_url: str = ""
    provision_token: str = ""


class ConfigError(ValueError):
    """Raised when required hosted-gateway configuration is missing/invalid."""


def _get_elidia_home() -> Path:
    # Local import: elidia_constants is the single source of truth for the
    # home dir, but we avoid loading it at module import time.
    from elidia_constants import get_elidia_home

    return get_elidia_home()


def _int_field(env: Mapping[str, str], name: str, default: int) -> int:
    raw = (env.get(name) or "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError as exc:
        raise ConfigError(f"{name} must be an integer, got {raw!r}") from exc


def load_config(env: Optional[Mapping[str, str]] = None) -> HostedGatewayConfig:
    """Build a ``HostedGatewayConfig`` from environment variables."""
    env = os.environ if env is None else env

    missing = [
        name
        for name in ("HOSTED_GATEWAY_JWKS_URL", "HOSTED_GATEWAY_AUDIENCE")
        if not (env.get(name) or "").strip()
    ]
    if missing:
        raise ConfigError(
            "missing required hosted-gateway config: " + ", ".join(missing)
        )

    port_min = _int_field(
        env, "HOSTED_GATEWAY_BACKEND_PORT_MIN", DEFAULT_BACKEND_PORT_MIN
    )
    port_max = _int_field(
        env, "HOSTED_GATEWAY_BACKEND_PORT_MAX", DEFAULT_BACKEND_PORT_MAX
    )
    if not (1 <= port_min <= port_max <= 65535):
        raise ConfigError(
            "HOSTED_GATEWAY_BACKEND_PORT_MIN/MAX must satisfy "
            "1 <= MIN <= MAX <= 65535"
        )

    tenants_raw = (env.get("HOSTED_GATEWAY_TENANTS_DIR") or "").strip()
    tenants_dir = (
        Path(tenants_raw).expanduser()
        if tenants_raw
        else _get_elidia_home() / DEFAULT_TENANTS_SUBDIR
    )

    scope = (env.get("HOSTED_GATEWAY_SCOPE") or DEFAULT_SCOPE).strip() or DEFAULT_SCOPE
    host = (env.get("HOSTED_GATEWAY_HOST") or DEFAULT_HOST).strip() or DEFAULT_HOST

    provision_url = (env.get("HOSTED_GATEWAY_PROVISION_URL") or "").strip()
    provision_token = (env.get("PROVISION_INTERNAL_TOKEN") or "").strip()
    if bool(provision_url) != bool(provision_token):
        raise ConfigError(
            "HOSTED_GATEWAY_PROVISION_URL and PROVISION_INTERNAL_TOKEN must be "
            "set together (or both unset)"
        )

    return HostedGatewayConfig(
        jwks_url=(env.get("HOSTED_GATEWAY_JWKS_URL") or "").strip(),
        audience=(env.get("HOSTED_GATEWAY_AUDIENCE") or "").strip(),
        issuer=(env.get("HOSTED_GATEWAY_ISSUER") or "").strip(),
        scope=scope,
        host=host,
        port=_int_field(env, "HOSTED_GATEWAY_PORT", DEFAULT_PORT),
        tenants_dir=tenants_dir,
        backend_port_range=(port_min, port_max),
        model_name=(env.get("API_SERVER_MODEL_NAME") or "").strip(),
        provision_url=provision_url,
        provision_token=provision_token,
    )


def build_app(config: HostedGatewayConfig) -> web.Application:
    """Build the hosted gateway aiohttp application from resolved config."""
    provisioner = KeyProvisioner(
        ProvisionerConfig(
            provision_url=config.provision_url,
            provision_token=config.provision_token,
        )
    )
    supervisor = Supervisor(
        SupervisorConfig(
            tenants_dir=config.tenants_dir,
            host=config.host,
            port_range=config.backend_port_range,
            model_name=config.model_name,
            provisioner=provisioner,
        )
    )
    resolver = TenantResolver(
        JwtConfig(
            jwks_url=config.jwks_url,
            audience=config.audience,
            issuer=config.issuer,
            required_scope=config.scope,
        )
    )
    return create_gateway_app(supervisor, resolver)


def main() -> int:
    """Resolve config, build the app, run until interrupted.

    Returns the process exit code (2 on configuration error) so systemd can
    distinguish a bad config from a successful run.
    """
    try:
        config = load_config()
    except ConfigError as exc:
        logger.error("hosted gateway config error: %s", exc)
        print(f"hosted gateway: {exc}", file=sys.stderr)
        return 2

    app = build_app(config)
    logger.info(
        "hosted gateway listening on http://%s:%d (jwks=%s, audience=%s, tenants=%s)",
        config.host,
        config.port,
        config.jwks_url,
        config.audience,
        config.tenants_dir,
    )
    web.run_app(app, host=config.host, port=config.port, access_log=None)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
