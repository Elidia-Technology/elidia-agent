"""Hosted multi-tenant gateway (process-per-tenant).

Spawns one ``api_server.py`` subprocess per portal user with an isolated
``ELIDIA_HOME`` and per-tenant ``API_SERVER_KEY``, so the single-user agent
core ships unchanged while each tenant gets OS-level isolation.
"""

from gateway.hosted.supervisor import (
    Supervisor,
    SupervisorConfig,
    TenantBackend,
)

__all__ = ["Supervisor", "SupervisorConfig", "TenantBackend"]
