"""Compose the hosted gateway: OAuth router + supervisor + proxy.

This is the HTTP entry point for ``/agent-v2``. Each request is:
1. verified (Portal OAuth JWT → tenant id) by the router,
2. routed to a per-tenant backend (spawned on demand) by the supervisor,
3. forwarded (HTTP/SSE) by the proxy.

The supervisor's spawn/health-check is synchronous and can take seconds, so
it runs in a thread executor to avoid blocking the event loop.
"""

from __future__ import annotations

import asyncio
from typing import Optional

from aiohttp import web

from gateway.hosted.proxy import proxy_to_backend
from gateway.hosted.router import JwtError, TenantResolver
from gateway.hosted.supervisor import Supervisor


class HostedGateway:
    """AIOHTTP application tying router → supervisor → proxy together."""

    def __init__(self, supervisor: Supervisor, resolver: TenantResolver):
        self._supervisor = supervisor
        self._resolver = resolver

    async def handle(self, request: web.Request) -> web.StreamResponse:
        auth_header = request.headers.get("Authorization", "")
        try:
            tenant_id = self._resolver.resolve(auth_header)
        except JwtError as exc:
            return web.json_response(
                {"error": {"message": str(exc), "type": "unauthorized"}},
                status=401,
            )

        try:
            backend = await asyncio.to_thread(
                self._supervisor.acquire, tenant_id
            )
        except (ValueError, RuntimeError) as exc:
            return web.json_response(
                {"error": {"message": str(exc), "type": "backend_unavailable"}},
                status=503,
            )

        return await proxy_to_backend(
            request, self._supervisor.backend_origin(backend)
        )

    async def on_cleanup(self, app: web.Application) -> None:
        self._supervisor.shutdown()


def create_gateway_app(
    supervisor: Supervisor,
    resolver: TenantResolver,
) -> web.Application:
    """Build the hosted gateway aiohttp application."""
    gateway = HostedGateway(supervisor, resolver)
    app = web.Application()
    app.on_cleanup.append(gateway.on_cleanup)
    # Catch-all route: every method/path is verified then proxied.
    app.router.add_route("*", "/{tail:.*}", gateway.handle)
    return app
