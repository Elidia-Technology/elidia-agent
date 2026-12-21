"""End-to-end test of the hosted gateway: real JWKS → JWT → tenant → in-process api_server.

The hosted gateway used to be a ``Supervisor`` (one backend process per tenant
on its own port) plus an HTTP proxy.  AIUT-3078 B5 replaced that with an
in-process ``WorkerPool`` and a shared ``APIServerAdapter(gateway_trusted=True)``
— there is no spawned process and no port to echo any more.  These tests pin
the behaviour that topology still guarantees at the HTTP boundary:

* a real RS256 token verified against a real JWKS endpoint unlocks gated
  routes, and every other caller is rejected with 401;
* the tenant id from the verified JWT (``sub``) reaches the handler's
  request-scoped ContextVars, so two tenants are served independently;
* public liveness routes stay reachable without a token but withhold the
  sensitive payload (``/health/detailed`` discloses topology only when
  verified).

The app is built exactly the way ``gateway.hosted.run.build_app`` builds it.
"""

import asyncio
import base64
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import jwt
import pytest
from aiohttp.test_utils import TestClient, TestServer
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from gateway.config import PlatformConfig
from gateway.hosted.router import JwtConfig, TenantResolver
from gateway.hosted.server import create_gateway_app
from gateway.hosted.worker_pool import WorkerPool, WorkerPoolConfig
from gateway.platforms.api_server import APIServerAdapter

AUDIENCE = "test-audience"
ISSUER = "https://developer.aiutils.io"
KID = "test-key"
MODEL_NAME = "test-model"


def _b64url_int(n: int) -> str:
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


@pytest.fixture(scope="module")
def keypair():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pub = key.public_key().public_numbers()
    jwks = {
        "keys": [
            {
                "kty": "RSA",
                "kid": KID,
                "use": "sig",
                "alg": "RS256",
                "n": _b64url_int(pub.n),
                "e": _b64url_int(pub.e),
            }
        ]
    }
    private_pem = key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    return {"jwks": jwks, "private_pem": private_pem}


@pytest.fixture(scope="module")
def jwks_url(keypair):
    body = json.dumps(keypair["jwks"]).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/.well-known/jwks.json":
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                self.send_response(404)
                self.end_headers()

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{port}/.well-known/jwks.json"
    server.shutdown()


def _sign(keypair, claims):
    return jwt.encode(claims, keypair["private_pem"], algorithm="RS256",
                      headers={"kid": KID})


def _valid_claims(**overrides):
    claims = {
        "sub": "alice",
        "scope": "agent_dashboard:access",
        "aud": AUDIENCE,
        "iss": ISSUER,
        "exp": time.time() + 3600,
    }
    claims.update(overrides)
    return claims


def _build_app(jwks_url):
    """Mirror ``gateway.hosted.run.build_app`` for the JWT auth mode."""
    pool = WorkerPool(WorkerPoolConfig(max_workers=2))
    resolver = TenantResolver(
        JwtConfig(jwks_url=jwks_url, audience=AUDIENCE, issuer=ISSUER)
    )
    api_config = PlatformConfig(enabled=True, extra={"model_name": MODEL_NAME})
    api_server = APIServerAdapter(api_config, gateway_trusted=True)
    return pool, create_gateway_app(pool, resolver, api_server)


@pytest.mark.asyncio
async def test_health_is_public(jwks_url):
    pool, app = _build_app(jwks_url)
    try:
        async with TestClient(TestServer(app)) as client:
            resp = await client.get("/health")
            assert resp.status == 200
            body = await resp.json()
            assert body == {"status": "ok", "platform": "elidia-agent"}
    finally:
        pool.shutdown()


@pytest.mark.asyncio
async def test_gated_route_rejects_missing_token(jwks_url):
    pool, app = _build_app(jwks_url)
    try:
        async with TestClient(TestServer(app)) as client:
            resp = await client.get("/v1/models")
            assert resp.status == 401
            body = await resp.json()
            assert body["error"]["type"] == "unauthorized"
    finally:
        pool.shutdown()


@pytest.mark.asyncio
async def test_gated_route_rejects_token_without_required_scope(jwks_url, keypair):
    pool, app = _build_app(jwks_url)
    try:
        async with TestClient(TestServer(app)) as client:
            token = _sign(keypair, _valid_claims(scope="something:else"))
            resp = await client.get(
                "/v1/models", headers={"Authorization": "Bearer " + token}
            )
            assert resp.status == 401
    finally:
        pool.shutdown()


@pytest.mark.asyncio
async def test_gated_route_accepts_valid_token(jwks_url, keypair):
    pool, app = _build_app(jwks_url)
    try:
        async with TestClient(TestServer(app)) as client:
            token = _sign(keypair, _valid_claims())
            resp = await client.get(
                "/v1/models", headers={"Authorization": "Bearer " + token}
            )
            assert resp.status == 200
            body = await resp.json()
            assert [m["id"] for m in body["data"]] == [MODEL_NAME]
    finally:
        pool.shutdown()


@pytest.mark.asyncio
async def test_health_detailed_discloses_topology_only_when_verified(jwks_url, keypair):
    pool, app = _build_app(jwks_url)
    try:
        async with TestClient(TestServer(app)) as client:
            anon = await client.get("/health/detailed")
            assert anon.status == 200
            anon_body = await anon.json()
            assert "pid" not in anon_body
            assert "platforms" not in anon_body

            token = _sign(keypair, _valid_claims())
            verified = await client.get(
                "/health/detailed", headers={"Authorization": "Bearer " + token}
            )
            assert verified.status == 200
            verified_body = await verified.json()
            assert isinstance(verified_body["pid"], int)
            assert "platforms" in verified_body
    finally:
        pool.shutdown()


@pytest.mark.asyncio
async def test_each_tenant_gets_its_own_request_scope(jwks_url, keypair, monkeypatch):
    """The verified JWT's ``sub`` is the tenant id the handler sees.

    ``/api/sessions`` resolves its store through
    ``APIServerAdapter._ensure_session_db()`` → ``store.factory.create_session_store(user_id=tenant)``,
    so recording the ``user_id`` each call receives observes the real
    request-scoped tenant set by the real middleware.  Two requests fired
    concurrently prove the ContextVars do not leak between requests.
    """
    import store.factory as factory_module

    seen = []

    class _FakeStore:
        def __init__(self, user_id):
            self.user_id = user_id

        def list_sessions_rich(self, **_kwargs):
            seen.append(self.user_id)
            return []

    monkeypatch.setattr(
        factory_module,
        "create_session_store",
        lambda *args, **kwargs: _FakeStore(kwargs.get("user_id")),
    )

    pool, app = _build_app(jwks_url)
    try:
        async with TestClient(TestServer(app)) as client:
            alice = _sign(keypair, _valid_claims(sub="alice"))
            bob = _sign(keypair, _valid_claims(sub="bob"))

            ra = await client.get("/api/sessions", headers={"Authorization": "Bearer " + alice})
            rb = await client.get("/api/sessions", headers={"Authorization": "Bearer " + bob})
            assert ra.status == 200
            assert rb.status == 200
            assert seen == ["alice", "bob"]

            seen.clear()
            results = await asyncio.gather(
                client.get("/api/sessions", headers={"Authorization": "Bearer " + alice}),
                client.get("/api/sessions", headers={"Authorization": "Bearer " + bob}),
            )
            assert [r.status for r in results] == [200, 200]
            assert sorted(seen) == ["alice", "bob"]
    finally:
        pool.shutdown()
