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
