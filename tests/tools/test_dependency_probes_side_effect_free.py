"""Availability probes must never install; ``elidia tools install`` must.

``elidia doctor``, the startup banner and every ``check_*_requirements()`` are
reachable from a plain CLI launch.  If a probe can trigger a ``pip install`` or
``scripts/install.sh``, merely launching the CLI mutates the environment — and
on a cold machine it blocks the launch for minutes.  Probes therefore only
report what is missing and name the explicit install command; that command is
the single surface that installs.
"""

from argparse import Namespace
from unittest.mock import patch

import pytest


_LOCAL_STT_CONFIG = {"enabled": True, "provider": "local"}


def _tripwire(what: str):
    """A stub that fails the test if the probe reaches an installer."""
    def _boom(*_a, **_kw):
        raise AssertionError(
            f"availability probe installed {what}; installs belong to "
            "`elidia tools install`"
        )
    return _boom


def _pip_tripwire():
    """Tripwire on the one function that actually runs pip."""
    return _tripwire("a package")


# ---------------------------------------------------------------------------
# lazy_deps.suppress_installs — the primitive every probe relies on
# ---------------------------------------------------------------------------

class TestSuppressInstalls:
    def test_ensure_never_installs_inside_the_context(self, monkeypatch):
        from tools import lazy_deps

        monkeypatch.setattr(lazy_deps, "feature_missing", lambda feature: ("edge-tts",))
        monkeypatch.setattr(lazy_deps, "_venv_pip_install", _pip_tripwire())

        with lazy_deps.suppress_installs():
            with pytest.raises(lazy_deps.FeatureUnavailable) as exc:
                lazy_deps.ensure("tts.edge", prompt=False)

        assert "suppressed" in str(exc.value)

    def test_flag_is_scoped_and_nestable(self, monkeypatch):
        from tools import lazy_deps

        monkeypatch.setattr(lazy_deps, "feature_missing", lambda feature: ("edge-tts",))
        monkeypatch.setattr(lazy_deps, "_venv_pip_install", _pip_tripwire())

        assert lazy_deps.lazy_installs_suppressed() is False
        with lazy_deps.suppress_installs():
            assert lazy_deps.lazy_installs_suppressed() is True
            with lazy_deps.suppress_installs():
                assert lazy_deps.lazy_installs_suppressed() is True
            assert lazy_deps.lazy_installs_suppressed() is True
        assert lazy_deps.lazy_installs_suppressed() is False

    def test_real_use_path_still_installs(self, monkeypatch):
        """Outside the context ``ensure`` keeps the lazy install."""
        from tools import lazy_deps

        installs = []
        monkeypatch.setattr(lazy_deps, "_allow_lazy_installs", lambda: True)
        monkeypatch.setattr(
            lazy_deps, "feature_missing", lambda feature: () if installs else ("edge-tts",)
        )
        monkeypatch.setattr(
            lazy_deps,
            "_venv_pip_install",
            lambda specs, timeout=300: installs.append(specs) or lazy_deps._InstallResult(
                success=True, stdout="", stderr=""
            ),
        )

        lazy_deps.ensure("tts.edge", prompt=False)

        assert installs == [("edge-tts",)]


# ---------------------------------------------------------------------------
# TTS: check_tts_requirements is a probe
# ---------------------------------------------------------------------------

class TestTtsProbeDoesNotInstall:
    @staticmethod
    def _force_missing(monkeypatch):
        from tools import lazy_deps

        monkeypatch.setattr(lazy_deps, "feature_missing", lambda feature: ("pkg",))
        monkeypatch.setattr(lazy_deps, "_venv_pip_install", _pip_tripwire())
        monkeypatch.setattr("tools.tts_tool._has_any_command_tts_provider", lambda: False)
        monkeypatch.setattr("tools.tts_tool.get_env_value", lambda name: None)
        monkeypatch.setattr("tools.tts_tool._check_neutts_available", lambda: False)
        monkeypatch.setattr("tools.tts_tool._check_kittentts_available", lambda: False)
        monkeypatch.setattr("tools.tts_tool._check_piper_available", lambda: False)

    def test_probe_reports_missing_without_installing(self, monkeypatch):
        self._force_missing(monkeypatch)

        from tools.tts_tool import check_tts_requirements

        assert check_tts_requirements() is False


# ---------------------------------------------------------------------------
# Image generation: check_image_generation_requirements is a probe
# ---------------------------------------------------------------------------

class TestImageProbeDoesNotInstall:
    def test_probe_reports_missing_without_installing(self, monkeypatch):
        from tools import lazy_deps

        monkeypatch.setattr(lazy_deps, "feature_missing", lambda feature: ("fal-client",))
        monkeypatch.setattr(lazy_deps, "_venv_pip_install", _pip_tripwire())
        monkeypatch.setattr("tools.image_generation_tool.check_fal_api_key", lambda: True)
        monkeypatch.setattr("tools.image_generation_tool.fal_client", None)
        monkeypatch.setattr("agent.image_gen_registry.list_providers", lambda: [])
        monkeypatch.setattr("elidia_cli.plugins._ensure_plugins_discovered", lambda: None)

        from tools.image_generation_tool import check_image_generation_requirements

        assert check_image_generation_requirements() is False


# ---------------------------------------------------------------------------
# Native Anthropic SDK: a probe must not install, and must not poison the cache
# ---------------------------------------------------------------------------

class TestAnthropicSdkProbe:
    def test_probe_returns_none_and_leaves_the_cache_open(self, monkeypatch):
        import sys

        from tools import lazy_deps

        monkeypatch.setattr(lazy_deps, "feature_missing", lambda feature: ("anthropic",))
        monkeypatch.setattr(lazy_deps, "_venv_pip_install", _pip_tripwire())
        monkeypatch.setitem(sys.modules, "anthropic", None)  # import → ImportError

        import agent.anthropic_adapter as adapter

        monkeypatch.setattr(adapter, "_anthropic_sdk", ...)

        with lazy_deps.suppress_installs():
            assert adapter._get_anthropic_sdk() is None

        # A probe must not cache "missing": the real path still gets to install.
        assert adapter._anthropic_sdk is ...


# ---------------------------------------------------------------------------
# Platform registry: status probes don't install, create_adapter does
# ---------------------------------------------------------------------------

class TestPlatformRequirementsProbe:
    @staticmethod
    def _entry():
        from gateway.platform_registry import PlatformEntry

        def _check():
            from tools.lazy_deps import ensure

            ensure("platform.slack", prompt=False)
            return True

        return PlatformEntry(
            name="slack-probe-test",
            label="Slack (probe test)",
            adapter_factory=lambda cfg: object(),
            check_fn=_check,
        )

    def test_probe_does_not_install(self, monkeypatch):
        from tools import lazy_deps
        from gateway.platform_registry import probe_requirements

        monkeypatch.setattr(lazy_deps, "feature_missing", lambda feature: ("slack-bolt",))
        monkeypatch.setattr(lazy_deps, "_venv_pip_install", _pip_tripwire())

        assert probe_requirements(self._entry()) is False

    def test_create_adapter_still_installs(self, monkeypatch):
        """The real startup path keeps the lazy install."""
        from tools import lazy_deps
        from gateway.platform_registry import PlatformRegistry

        installs = []
        monkeypatch.setattr(lazy_deps, "_allow_lazy_installs", lambda: True)
        monkeypatch.setattr(
            lazy_deps, "feature_missing", lambda feature: () if installs else ("slack-bolt",)
        )
        monkeypatch.setattr(
            lazy_deps,
            "_venv_pip_install",
            lambda specs, timeout=300: installs.append(specs) or lazy_deps._InstallResult(
                success=True, stdout="", stderr=""
            ),
        )

        registry = PlatformRegistry()
        registry.register(self._entry())

        assert registry.create_adapter("slack-probe-test", None) is not None
        assert installs == [("slack-bolt",)]


# ---------------------------------------------------------------------------
# STT: check_voice_requirements is a probe
# ---------------------------------------------------------------------------

class TestVoiceProbeDoesNotInstall:
    def test_requirement_check_never_triggers_lazy_install(self, monkeypatch):
        monkeypatch.setattr("tools.voice_mode._audio_available", lambda: True)
        monkeypatch.setattr(
            "tools.voice_mode.detect_audio_environment",
            lambda: {"available": True, "warnings": [], "notices": []},
        )
        monkeypatch.setattr(
            "tools.transcription_tools._load_stt_config",
            lambda: dict(_LOCAL_STT_CONFIG),
        )
        monkeypatch.setattr("tools.transcription_tools._HAS_FASTER_WHISPER", False)
        monkeypatch.setattr("tools.transcription_tools._has_local_command", lambda: False)
        monkeypatch.setattr(
            "tools.transcription_tools._try_lazy_install_stt",
            _tripwire("faster-whisper"),
        )

        from tools.voice_mode import check_voice_requirements

        result = check_voice_requirements()

        assert result["stt_available"] is False
        assert result["available"] is False

    def test_missing_stt_hint_names_the_install_command(self, monkeypatch):
        monkeypatch.setattr("tools.voice_mode._audio_available", lambda: True)
        monkeypatch.setattr(
            "tools.voice_mode.detect_audio_environment",
            lambda: {"available": True, "warnings": [], "notices": []},
        )
        monkeypatch.setattr(
            "tools.transcription_tools._load_stt_config",
            lambda: dict(_LOCAL_STT_CONFIG),
        )
        monkeypatch.setattr("tools.transcription_tools._HAS_FASTER_WHISPER", False)
        monkeypatch.setattr("tools.transcription_tools._has_local_command", lambda: False)
        monkeypatch.setattr(
            "tools.transcription_tools._try_lazy_install_stt",
            _tripwire("faster-whisper"),
        )

        from tools.voice_mode import check_voice_requirements

        details = check_voice_requirements()["details"]

        assert "elidia tools install stt" in details


# ---------------------------------------------------------------------------
# _get_provider: probe mode vs the real transcription path
# ---------------------------------------------------------------------------

class TestGetProviderLazyInstallGate:
    @staticmethod
    def _patch_local_stt_unavailable(monkeypatch):
        monkeypatch.setattr("tools.transcription_tools._HAS_FASTER_WHISPER", False)
        monkeypatch.setattr("tools.transcription_tools._has_local_command", lambda: False)

    def test_probe_mode_skips_lazy_install(self, monkeypatch):
        self._patch_local_stt_unavailable(monkeypatch)
        monkeypatch.setattr(
            "tools.transcription_tools._try_lazy_install_stt",
            _tripwire("faster-whisper"),
        )

        from tools.transcription_tools import _get_provider

        assert _get_provider(dict(_LOCAL_STT_CONFIG), allow_lazy_install=False) == "none"

    def test_default_mode_still_lazy_installs(self, monkeypatch):
        """The real transcription path keeps the install-on-first-use behaviour."""
        self._patch_local_stt_unavailable(monkeypatch)
        monkeypatch.setattr(
            "tools.transcription_tools._try_lazy_install_stt", lambda: True
        )

        from tools.transcription_tools import _get_provider

        assert _get_provider(dict(_LOCAL_STT_CONFIG)) == "local"


# ---------------------------------------------------------------------------
# elidia tools install <dep>
# ---------------------------------------------------------------------------

class TestToolsInstallCommand:
    @staticmethod
    def _run(name):
        from elidia_cli.tools_config import tools_install_command

        return tools_install_command(Namespace(dependency=name))

    def test_os_dependency_routes_to_install_script(self):
        with patch(
            "elidia_cli.dep_ensure.ensure_dependency", return_value=True
        ) as ensure:
            self._run("node")

        ensure.assert_called_once_with("node", interactive=False)

    def test_browser_dependency_is_installable(self):
        with patch(
            "elidia_cli.dep_ensure.ensure_dependency", return_value=True
        ) as ensure:
            self._run("browser")

        ensure.assert_called_once_with("browser", interactive=False)

    def test_failed_os_install_exits_nonzero(self, capsys):
        with patch("elidia_cli.dep_ensure.ensure_dependency", return_value=False):
            with pytest.raises(SystemExit) as exc:
                self._run("ffmpeg")

        assert exc.value.code == 1
        assert "--ensure ffmpeg" in capsys.readouterr().out

    def test_stt_routes_to_lazy_deps(self):
        with patch("tools.lazy_deps.ensure") as ensure:
            self._run("stt")

        ensure.assert_called_once_with("stt.faster_whisper", prompt=False)

    def test_failed_stt_install_exits_nonzero_and_shows_manual_command(self, capsys):
        from tools.lazy_deps import FeatureUnavailable

        failure = FeatureUnavailable("stt.faster_whisper", ("faster-whisper",), "boom")
        with patch("tools.lazy_deps.ensure", side_effect=failure):
            with pytest.raises(SystemExit) as exc:
                self._run("stt")

        assert exc.value.code == 1
        assert "faster-whisper" in capsys.readouterr().out

    def test_unknown_dependency_exits_nonzero(self, capsys):
        with pytest.raises(SystemExit) as exc:
            self._run("cuda")

        assert exc.value.code == 1
        out = capsys.readouterr().out
        assert "Unknown dependency 'cuda'" in out
        assert "node, browser, ripgrep, ffmpeg, stt" in out

    def test_missing_argument_exits_nonzero(self, capsys):
        with pytest.raises(SystemExit) as exc:
            self._run(None)

        assert exc.value.code == 1
        assert "Usage: elidia tools install" in capsys.readouterr().out
