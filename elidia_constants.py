"""Shared constants for Elidia Agent.

Import-safe module with no dependencies — can be imported from anywhere
without risk of circular imports.
"""

import os
import sysconfig
from contextvars import ContextVar, Token
from pathlib import Path


_profile_fallback_warned: bool = False
_UNSET = object()
_ELIDIA_HOME_OVERRIDE: ContextVar[str | object] = ContextVar(
    "_ELIDIA_HOME_OVERRIDE", default=_UNSET
)


def set_elidia_home_override(path: str | Path | None) -> Token:
    """Set a context-local Elidia home override and return its reset token.

    This is for in-process, per-task scoping.  It deliberately does not mutate
    ``os.environ`` because that is shared by every thread in the process.
    """
    value: str | object = _UNSET if path is None else str(path)
    return _ELIDIA_HOME_OVERRIDE.set(value)


def reset_elidia_home_override(token: Token) -> None:
    """Restore the previous context-local Elidia home override."""
    _ELIDIA_HOME_OVERRIDE.reset(token)


def get_elidia_home_override() -> str | None:
    """Return the active context-local Elidia home override, if any."""
    override = _ELIDIA_HOME_OVERRIDE.get()
    if override is _UNSET or not override:
        return None
    return str(override)


def get_elidia_home() -> Path:
    """Return the Elidia home directory (default: ~/.elidia).

    Reads ELIDIA_HOME env var, falls back to ~/.elidia.
    This is the single source of truth — all other copies should import this.

    When ``ELIDIA_HOME`` is unset but an ``active_profile`` file indicates
    a non-default profile is active, logs a loud one-shot warning to
    ``errors.log`` so cross-profile data corruption is diagnosable instead
    of silent.  Behavior is unchanged otherwise — we still return
    ``~/.elidia`` — because raising here would brick 30+ module-level
    callers that import this at load time.  Subprocess spawners are
    expected to propagate ``ELIDIA_HOME`` explicitly (see the systemd
    template in ``elidia_cli/gateway.py`` and the kanban dispatcher in
    ``elidia_cli/kanban_db.py``).  See https://github.com/Elidia-Technology/elidia-agent/issues/18594.
    """
    override = get_elidia_home_override()
    if override:
        return Path(override)

    val = os.environ.get("ELIDIA_HOME", "").strip()
    if val:
        return Path(val)

    # Migration shim (pre-rebrand installs).  Prefer ELIDIA_HOME above; if it
    # is unset, honor a legacy HERMES_HOME left behind by an older install, and
    # transparently migrate a legacy ~/.hermes directory to ~/.elidia.  Both
    # are best-effort and idempotent — after a successful move the legacy dir
    # no longer exists, so later calls fall straight through to ~/.elidia.
    legacy_env = os.environ.get("HERMES_HOME", "").strip()
    if legacy_env:
        return Path(legacy_env)

    # The whole probe is best-effort: ``Path.exists()`` re-raises EACCES (only
    # ENOENT/ENOTDIR/EBADF/ELOOP are swallowed), so when the calling user
    # cannot read their own home — a sudo'd service install resolving root's
    # home, a container, CI — an unguarded ``exists()`` would abort
    # get_elidia_home() with PermissionError instead of falling through.
    try:
        legacy_dir = Path.home() / ".hermes"
        elidia_dir = Path.home() / ".elidia"
        if legacy_dir.exists() and not elidia_dir.exists():
            legacy_dir.rename(elidia_dir)
    except OSError:
        pass  # best-effort; fall through to the default below

    # Guard: if a non-default profile is sticky-active, warn once that
    # the fallback to the default profile is almost certainly wrong.
    global _profile_fallback_warned
    if not _profile_fallback_warned:
        try:
            # Inline the default-root resolution from get_default_elidia_root()
            # to stay import-safe (this function is called from module scope
            # in 30+ files; we cannot afford to trigger logging setup here).
            active_path = (Path.home() / ".elidia" / "active_profile")
            active = active_path.read_text().strip() if active_path.exists() else ""
        except (UnicodeDecodeError, OSError):
            active = ""
        if active and active != "default":
            _profile_fallback_warned = True
            # Write directly to stderr.  We intentionally do NOT route this
            # through ``logging`` because (a) this function is called at
            # module-import time from 30+ sites, often before logging is
            # configured, and (b) root-logger propagation would double-emit
            # on consoles where a StreamHandler is already attached.
            import sys
            msg = (
                f"[ELIDIA_HOME fallback] ELIDIA_HOME is unset but active "
                f"profile is {active!r}. Falling back to ~/.elidia, which "
                f"is the DEFAULT profile — not {active!r}. Any data this "
                f"process writes will land in the wrong profile. The "
                f"subprocess spawner should pass ELIDIA_HOME explicitly "
                f"(see issue #18594)."
            )
            try:
                sys.stderr.write(msg + "\n")
                sys.stderr.flush()
            except Exception:
                pass

    return Path.home() / ".elidia"


def get_default_elidia_root() -> Path:
    """Return the root Elidia directory for profile-level operations.

    In standard deployments this is ``~/.elidia``.

    In Docker or custom deployments where ``ELIDIA_HOME`` points outside
    ``~/.elidia`` (e.g. ``/opt/data``), returns ``ELIDIA_HOME`` directly
    — that IS the root.

    In profile mode where ``ELIDIA_HOME`` is ``<root>/profiles/<name>``,
    returns ``<root>`` so that ``profile list`` can see all profiles.
    Works both for standard (``~/.elidia/profiles/coder``) and Docker
    (``/opt/data/profiles/coder``) layouts.

    Import-safe — no dependencies beyond stdlib.
    """
    native_home = Path.home() / ".elidia"
    env_home = os.environ.get("ELIDIA_HOME", "")
    if not env_home:
        return native_home
    env_path = Path(env_home)
    try:
        env_path.resolve().relative_to(native_home.resolve())
        # ELIDIA_HOME is under ~/.elidia (normal or profile mode)
        return native_home
    except ValueError:
        pass

    # Docker / custom deployment.
    # Check if this is a profile path: <root>/profiles/<name>
    # If the immediate parent dir is named "profiles", the root is
    # the grandparent — this covers Docker profiles correctly.
    if env_path.parent.name == "profiles":
        return env_path.parent.parent

    # Not a profile path — ELIDIA_HOME itself is the root
    return env_path


def _get_packaged_data_dir(name: str) -> Path | None:
    """Return the installed location of a bundled data tree, if one exists.

    Used to discover bundled skills/optional-skills/locales in an installed
    distribution. Resolution order, first existing wins:

    1. ``<site-packages>/elidia_cli/_data/<name>`` -- where wheels from 3.0.2
       on ship them (copied in at build time by ``setup.py``). Inside the
       package, so a wheel install only writes to site-packages and needs no
       write access to the interpreter prefix.
    2. ``<sysconfig data|purelib|platlib>/<name>`` -- where wheels <= 3.0.1
       emitted them via setuptools data_files (the interpreter prefix). Kept so
       an already-installed older wheel keeps resolving its own trees.
    """
    candidates = [Path(__file__).resolve().parent / "elidia_cli" / "_data" / name]
    for scheme in ("data", "purelib", "platlib"):
        raw = sysconfig.get_path(scheme)
        if raw:
            candidates.append(Path(raw) / name)
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def get_optional_skills_dir(default: Path | None = None) -> Path:
    """Return the optional-skills directory, honoring package-manager wrappers.

    Packaged installs may ship ``optional-skills`` outside the Python package
    tree and expose it via ``ELIDIA_OPTIONAL_SKILLS``.
    """
    override = os.getenv("ELIDIA_OPTIONAL_SKILLS", "").strip()
    if override:
        return Path(override)
    packaged = _get_packaged_data_dir("optional-skills")
    if packaged is not None:
        return packaged
    if default is not None:
        return default
    return get_elidia_home() / "optional-skills"


def get_optional_mcps_dir(default: Path | None = None) -> Path:
    """Return the optional-mcps directory, honoring package-manager wrappers.

    Mirrors :func:`get_optional_skills_dir` for the MCP catalog (Elidia-approved
    Model Context Protocol servers shipped with the repo but disabled by
    default). Packaged installs may ship ``optional-mcps`` outside the Python
    package tree and expose it via ``ELIDIA_OPTIONAL_MCPS``.
    """
    override = os.getenv("ELIDIA_OPTIONAL_MCPS", "").strip()
    if override:
        return Path(override)
    packaged = _get_packaged_data_dir("optional-mcps")
    if packaged is not None:
        return packaged
    if default is not None:
        return default
    return get_elidia_home() / "optional-mcps"


def get_bundled_skills_dir(default: Path | None = None) -> Path:
    """Return the bundled skills directory for source and packaged installs.

    Resolution order:
        1. ``ELIDIA_BUNDLED_SKILLS`` env var (Nix wrapper / explicit override)
        2. Wheel-installed tree (``<site-packages>/elidia_cli/_data/skills`` for
           wheels from 3.0.2 on, ``<sysconfig data>/skills`` for <= 3.0.1)
        3. Caller-supplied ``default`` (typically the source-checkout path)
        4. ``<ELIDIA_HOME>/skills`` last-resort
    """
    override = os.getenv("ELIDIA_BUNDLED_SKILLS", "").strip()
    if override:
        return Path(override)
    packaged = _get_packaged_data_dir("skills")
    if packaged is not None:
        return packaged
    if default is not None:
        return default
    return get_elidia_home() / "skills"


def get_elidia_dir(new_subpath: str, old_name: str) -> Path:
    """Resolve an Elidia subdirectory with backward compatibility.

    New installs get the consolidated layout (e.g. ``cache/images``).
    Existing installs that already have the old path (e.g. ``image_cache``)
    keep using it — no migration required.

    Args:
        new_subpath: Preferred path relative to ELIDIA_HOME (e.g. ``"cache/images"``).
        old_name: Legacy path relative to ELIDIA_HOME (e.g. ``"image_cache"``).

    Returns:
        Absolute ``Path`` — old location if it exists on disk, otherwise the new one.
    """
    home = get_elidia_home()
    old_path = home / old_name
    if old_path.exists():
        return old_path
    return home / new_subpath


def display_elidia_home() -> str:
    """Return a user-friendly display string for the current ELIDIA_HOME.

    Uses ``~/`` shorthand for readability::

        default:  ``~/.elidia``
        profile:  ``~/.elidia/profiles/coder``
        custom:   ``/opt/elidia-custom``

    Use this in **user-facing** print/log messages instead of hardcoding
    ``~/.elidia``.  For code that needs a real ``Path``, use
    :func:`get_elidia_home` instead.
    """
    home = get_elidia_home()
    try:
        return "~/" + str(home.relative_to(Path.home()))
    except ValueError:
        return str(home)


def secure_parent_dir(path: Path) -> None:
    """Chmod ``0o700`` on the parent directory of *path*, but only if safe.

    Refuses to chmod ``/`` or any top-level directory (resolved parent with
    fewer than 3 parts, i.e. ``/`` or any direct child like ``/usr``) to
    prevent catastrophic host bricking when ``ELIDIA_HOME`` or other path
    env vars resolve to an unexpected location.

    See https://github.com/Elidia-Technology/elidia-agent/issues/25821.
    """
    parent = path.parent.resolve()
    # Refuse root and its direct children (/usr, /home, /var, /tmp, …).
    if parent == Path("/") or len(parent.parts) < 3:
        return
    try:
        os.chmod(parent, 0o700)
    except OSError:
        pass


def get_subprocess_home() -> str | None:
    """Return a per-profile HOME directory for subprocesses, or None.

    When ``{ELIDIA_HOME}/home/`` exists on disk, subprocesses should use it
    as ``HOME`` so system tools (git, ssh, gh, npm …) write their configs
    inside the Elidia data directory instead of the OS-level ``/root`` or
    ``~/``.  This provides:

    * **Docker persistence** — tool configs land inside the persistent volume.
    * **Profile isolation** — each profile gets its own git identity, SSH
      keys, gh tokens, etc.

    The Python process's own ``os.environ["HOME"]`` and ``Path.home()`` are
    **never** modified — only subprocess environments should inject this value.
    Activation is directory-based: if the ``home/`` subdirectory doesn't
    exist, returns ``None`` and behavior is unchanged.
    """
    elidia_home = get_elidia_home_override() or os.getenv("ELIDIA_HOME")
    if not elidia_home:
        return None
    profile_home = os.path.join(elidia_home, "home")
    if os.path.isdir(profile_home):
        return profile_home
    return None


VALID_REASONING_EFFORTS = ("minimal", "low", "medium", "high", "xhigh")


def parse_reasoning_effort(effort: str) -> dict | None:
    """Parse a reasoning effort level into a config dict.

    Valid levels: "none", "minimal", "low", "medium", "high", "xhigh".
    Returns None when the input is empty or unrecognized (caller uses default).
    Returns {"enabled": False} for "none".
    Returns {"enabled": True, "effort": <level>} for valid effort levels.
    """
    if not effort or not effort.strip():
        return None
    effort = effort.strip().lower()
    if effort == "none":
        return {"enabled": False}
    if effort in VALID_REASONING_EFFORTS:
        return {"enabled": True, "effort": effort}
    return None


def is_termux() -> bool:
    """Return True when running inside a Termux (Android) environment.

    Checks ``TERMUX_VERSION`` (set by Termux) or the Termux-specific
    ``PREFIX`` path.  Import-safe — no heavy deps.
    """
    prefix = os.getenv("PREFIX", "")
    return bool(os.getenv("TERMUX_VERSION") or "com.termux/files/usr" in prefix)


_wsl_detected: bool | None = None


def is_wsl() -> bool:
    """Return True when running inside WSL (Windows Subsystem for Linux).

    Checks ``/proc/version`` for the ``microsoft`` marker that both WSL1
    and WSL2 inject.  Result is cached for the process lifetime.
    Import-safe — no heavy deps.
    """
    global _wsl_detected
    if _wsl_detected is not None:
        return _wsl_detected
    try:
        with open("/proc/version", "r", encoding="utf-8") as f:
            _wsl_detected = "microsoft" in f.read().lower()
    except Exception:
        _wsl_detected = False
    return _wsl_detected


_container_detected: bool | None = None


def is_container() -> bool:
    """Return True when running inside a Docker/Podman container.

    Checks ``/.dockerenv`` (Docker), ``/run/.containerenv`` (Podman),
    and ``/proc/1/cgroup`` for container runtime markers.  Result is
    cached for the process lifetime.  Import-safe — no heavy deps.
    """
    global _container_detected
    if _container_detected is not None:
        return _container_detected
    if os.path.exists("/.dockerenv"):
        _container_detected = True
        return True
    if os.path.exists("/run/.containerenv"):
        _container_detected = True
        return True
    try:
        with open("/proc/1/cgroup", "r", encoding="utf-8") as f:
            cgroup = f.read()
            if "docker" in cgroup or "podman" in cgroup or "/lxc/" in cgroup:
                _container_detected = True
                return True
    except OSError:
        pass
    _container_detected = False
    return False


# ─── Well-Known Paths ─────────────────────────────────────────────────────────


def get_config_path() -> Path:
    """Return the path to ``config.yaml`` under ELIDIA_HOME.

    Replaces the ``get_elidia_home() / "config.yaml"`` pattern repeated
    in 7+ files (skill_utils.py, elidia_logging.py, elidia_time.py, etc.).
    """
    return get_elidia_home() / "config.yaml"


def get_skills_dir() -> Path:
    """Return the path to the skills directory under ELIDIA_HOME."""
    return get_elidia_home() / "skills"



def get_env_path() -> Path:
    """Return the path to the ``.env`` file under ELIDIA_HOME."""
    return get_elidia_home() / ".env"


# ─── Network Preferences ─────────────────────────────────────────────────────


def apply_ipv4_preference(force: bool = False) -> None:
    """Monkey-patch ``socket.getaddrinfo`` to prefer IPv4 connections.

    On servers with broken or unreachable IPv6, Python tries AAAA records
    first and hangs for the full TCP timeout before falling back to IPv4.
    This affects httpx, requests, urllib, the OpenAI SDK — everything that
    uses ``socket.getaddrinfo``.

    When *force* is True, patches ``getaddrinfo`` so that calls with
    ``family=AF_UNSPEC`` (the default) resolve as ``AF_INET`` instead,
    skipping IPv6 entirely.  If no A record exists, falls back to the
    original unfiltered resolution so pure-IPv6 hosts still work.

    Safe to call multiple times — only patches once.
    Set ``network.force_ipv4: true`` in ``config.yaml`` to enable.
    """
    if not force:
        return

    import socket

    # Guard against double-patching
    if getattr(socket.getaddrinfo, "_elidia_ipv4_patched", False):
        return

    _original_getaddrinfo = socket.getaddrinfo

    def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
        if family == 0:  # AF_UNSPEC — caller didn't request a specific family
            try:
                return _original_getaddrinfo(
                    host, port, socket.AF_INET, type, proto, flags
                )
            except socket.gaierror:
                # No A record — fall back to full resolution (pure-IPv6 hosts)
                return _original_getaddrinfo(host, port, family, type, proto, flags)
        return _original_getaddrinfo(host, port, family, type, proto, flags)

    _ipv4_getaddrinfo._elidia_ipv4_patched = True  # type: ignore[attr-defined]
    socket.getaddrinfo = _ipv4_getaddrinfo  # type: ignore[assignment]


# ─── Streaming Response Constants ────────────────────────────────────────────

# Response ID for partial stream stubs used during error recovery
PARTIAL_STREAM_STUB_ID = "partial-stream-stub"

FINISH_REASON_LENGTH = "length"


OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
OPENROUTER_MODELS_URL = f"{OPENROUTER_BASE_URL}/models"

# The branch the published repository ships on (both GitHub remotes default
# to ``master``; there is no ``main``). `elidia update` targets it and the
# update banner compares against ``origin/<branch>``. A hard-coded "main"
# made both paths fail — the archive URL 404'd and ``git rev-list
# HEAD..origin/main`` raised "unknown revision". Keep this the single source
# of truth; --branch still overrides it per invocation.
DEFAULT_UPDATE_BRANCH = "master"
