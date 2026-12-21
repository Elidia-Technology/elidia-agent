"""Shared fixtures for docker-image integration tests.

Tests in this directory build the image with the current ``Dockerfile``
and exercise it via ``docker run``. They skip when Docker is unavailable
(e.g. on developer laptops without a daemon).

Override the image with ``ELIDIA_TEST_IMAGE`` env var to point at a pre-built
image (faster local iteration); otherwise the ``built_image`` fixture builds
the repo's Dockerfile once per session.

Docker tests need longer timeouts than the suite default (30s), so every
test under this directory is granted a 180s default via
``pytest.mark.timeout`` applied at collection time.
"""
from __future__ import annotations

import fcntl
import os
import shutil
import subprocess
import tempfile
from collections.abc import Iterator

import pytest

IMAGE_TAG = os.environ.get("ELIDIA_TEST_IMAGE", "elidia-agent-harness:latest")


def _docker_available() -> bool:
    """Return True iff a docker CLI is on PATH and the daemon answers."""
    if shutil.which("docker") is None:
        return False
    try:
        r = subprocess.run(
            ["docker", "info"], capture_output=True, timeout=5,
        )
        return r.returncode == 0
    except (subprocess.TimeoutExpired, OSError):
        return False


def _image_present(tag: str) -> bool:
    """Return True iff ``tag`` already exists in the local daemon."""
    try:
        r = subprocess.run(
            ["docker", "image", "inspect", tag],
            capture_output=True, timeout=60,
        )
        return r.returncode == 0
    except (subprocess.TimeoutExpired, OSError):
        return False


def _build_image(tag: str) -> None:
    """Build ``tag`` from the repo ``Dockerfile``, once across processes.

    The canonical runner starts one pytest process per test file, so every
    docker file reaches this point at the same time. ``flock`` serialises
    them: the winner builds, everyone else finds the image already present
    and returns immediately instead of duplicating a multi-GB build.
    """
    repo_root = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", ".."),
    )
    safe = tag.replace("/", "_").replace(":", "_")
    lock_path = os.path.join(tempfile.gettempdir(), f"elidia-docker-{safe}.lock")
    with open(lock_path, "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            if _image_present(tag):
                return
            result = subprocess.run(
                ["docker", "build", "-t", tag, repo_root],
                capture_output=True, text=True, timeout=7200,
            )
            assert result.returncode == 0, (
                f"docker build failed:\n{result.stderr[-2000:]}"
            )
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)


def pytest_collection_modifyitems(config, items):  # noqa: D401 - pytest hook
    """Apply docker-suite policy: timeout bump + skip on missing docker.

    A missing image is built here, during collection, because
    ``pytest-timeout`` arms its 180s timer over the whole runtest protocol —
    a ``built_image`` fixture that builds inside item setup is killed
    mid-build and every test errors out (observed: 11 files, 43 tests, all
    "Timeout (>180.0s)"). Collection is not timed, so the build belongs
    here. ``ELIDIA_TEST_IMAGE`` (what CI sets) still short-circuits it, and
    ``--collect-only`` never builds.
    """
    docker_ok = _docker_available()
    skip_docker = pytest.mark.skip(
        reason="Docker not available or daemon not running",
    )
    extend_timeout = pytest.mark.timeout(180)
    docker_items = [
        item for item in items
        if "tests/docker/" in str(item.fspath).replace(os.sep, "/")
    ]
    if (
        docker_items
        and docker_ok
        and not os.environ.get("ELIDIA_TEST_IMAGE")
        and not getattr(config.option, "collectonly", False)
        and not _image_present(IMAGE_TAG)
    ):
        _build_image(IMAGE_TAG)
    for item in docker_items:
        item.add_marker(extend_timeout)
        if not docker_ok:
            item.add_marker(skip_docker)


@pytest.fixture(scope="session")
def built_image() -> str:
    """Return the image the docker tests run against.

    Override with ``ELIDIA_TEST_IMAGE`` env var to point at a pre-built
    image (CI does this); otherwise an existing ``elidia-agent-harness``
    image is reused and only a missing one is built (the build normally
    already happened in ``pytest_collection_modifyitems``).
    """
    if os.environ.get("ELIDIA_TEST_IMAGE"):
        return IMAGE_TAG
    if not _image_present(IMAGE_TAG):
        _build_image(IMAGE_TAG)
    return IMAGE_TAG


@pytest.fixture
def container_name(request) -> Iterator[str]:
    """Generate a unique container name and ensure cleanup on test exit."""
    safe = request.node.name.replace("[", "_").replace("]", "_")
    name = f"elidia-test-{safe}"
    yield name
    subprocess.run(
        ["docker", "rm", "-f", name],
        capture_output=True, timeout=10,
    )


# ---------------------------------------------------------------------------
# docker_exec — default to the unprivileged elidia user
# ---------------------------------------------------------------------------
#
# Background: every Elidia runtime path inside the container drops to UID
# 10000 (the ``elidia`` user) via ``s6-setuidgid elidia``. ``docker exec``
# without ``-u`` runs as root, which is **not** representative of how
# production code executes. PR #30136 review caught a real regression
# this way — ``Path('/proc/1/exe').resolve()`` works as root and silently
# fails (PermissionError swallowed) for elidia, so a test that ran as root
# couldn't catch a feature that was inert for the actual runtime user.
#
# Tests in this directory MUST exercise the realistic user context. The
# helpers below run every probe under ``-u elidia`` unless a specific
# test explicitly opts into ``user="root"`` (rare — e.g. inspecting
# /proc/1/exe itself, chowning a volume).
# ---------------------------------------------------------------------------


def docker_exec(
    container: str,
    *args: str,
    user: str = "elidia",
    timeout: int = 30,
    extra_docker_args: tuple[str, ...] = (),
) -> subprocess.CompletedProcess[str]:
    """Run a command inside ``container`` as ``user`` (default: elidia).

    Returns the CompletedProcess with text=True, capture_output=True.

    Pass ``user="root"`` only when the test specifically needs root
    capabilities (e.g. reading /proc/1/exe, manipulating ownership).
    Most tests should use the default.
    """
    cmd = ["docker", "exec", "-u", user, *extra_docker_args, container, *args]
    return subprocess.run(
        cmd, capture_output=True, text=True, timeout=timeout,
    )


def docker_exec_sh(
    container: str,
    command: str,
    *,
    user: str = "elidia",
    timeout: int = 30,
) -> subprocess.CompletedProcess[str]:
    """Run ``sh -c <command>`` inside the container as ``user``."""
    return docker_exec(
        container, "sh", "-c", command, user=user, timeout=timeout,
    )
