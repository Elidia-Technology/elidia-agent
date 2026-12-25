"""Tests for uv-tool install detection in the update path (issue #29700).

``uv tool install elidia-agent-cli`` lives outside any venv, so the previous
``uv pip install --upgrade`` update path failed with ``No virtual
environment found``. ``is_uv_tool_install`` should detect this layout and
both the user-facing recommended command and the actual
``_cmd_update_pip`` subprocess invocation should switch to
``uv tool upgrade elidia-agent-cli``.

Detection is restricted to properties of the running interpreter
(``sys.prefix`` / ``sys.executable``) so a pip/venv install on a machine
that also has ``uv tool install elidia-agent-cli`` does not get misclassified.
"""
from __future__ import annotations

import subprocess
from types import SimpleNamespace
from unittest.mock import patch

import pytest


# ---------------------------------------------------------------------------
# Managed-uv compatibility for tests that patch shutil.which
# ---------------------------------------------------------------------------
# The production code now uses ``ensure_uv()`` / ``update_managed_uv()``
# instead of ``shutil.which("uv")``.  Many tests in this file patch
# ``shutil.which`` to control whether uv is "available" — these autouse
# fixtures make the managed_uv functions delegate to the patched
# ``shutil.which`` so the existing test setup keeps working without
# per-test changes.
@pytest.fixture(autouse=True)
def _patch_managed_uv(request):
    """Make managed_uv helpers follow shutil.which mocking in tests."""
    import shutil

    # resolve_uv delegates to shutil.which("uv") so that test patches
    # on shutil.which flow through naturally.
    def _fake_resolve_uv():
        return shutil.which("uv")

    def _fake_ensure_uv():
        path = shutil.which("uv")
        return (path, False)  # never freshly bootstrapped in tests

    def _fake_update_managed_uv():
        return None  # never actually self-update in tests

    def _fake_rebuild_venv(*args, **kwargs):
        return True  # no-op in tests

    with patch("elidia_cli.managed_uv.resolve_uv", side_effect=_fake_resolve_uv), \
         patch("elidia_cli.managed_uv.ensure_uv", side_effect=_fake_ensure_uv), \
         patch("elidia_cli.managed_uv.update_managed_uv", side_effect=_fake_update_managed_uv), \
         patch("elidia_cli.managed_uv.rebuild_venv", side_effect=_fake_rebuild_venv):
        yield


# ---------------------------------------------------------------------------
# is_uv_tool_install
# ---------------------------------------------------------------------------


class TestIsUvToolInstall:
    def test_returns_true_when_sys_prefix_matches_uv_tool_layout(self):
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/home/user/.local/share/uv/tools/elidia-agent"):
            assert config.is_uv_tool_install() is True

    def test_returns_true_when_sys_executable_matches_uv_tool_layout(self):
        """Some uv-tool layouts surface the marker on ``sys.executable`` (bin/python)."""
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/some/unrelated/venv"), \
             patch.object(
                 config.sys,
                 "executable",
                 "/home/user/.local/share/uv/tools/elidia-agent/bin/python",
             ):
            assert config.is_uv_tool_install() is True

    def test_returns_false_when_neither_prefix_nor_executable_matches(self):
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/some/unrelated/venv"), \
             patch.object(config.sys, "executable", "/usr/bin/python3"):
            assert config.is_uv_tool_install() is False

    def test_does_not_consult_uv_tool_list(self):
        """Detection must NOT shell out: ``uv tool list`` would false-positive
        when the active install is pip/venv but the machine also has
        ``uv tool install elidia-agent-cli`` somewhere on disk. Copilot review on
        PR #29703 flagged this; the fix is to never call ``uv tool list``
        from the detection path."""
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/some/unrelated/venv"), \
             patch.object(config.sys, "executable", "/usr/bin/python3"), \
             patch("subprocess.run") as mock_run:
            assert config.is_uv_tool_install() is False
            mock_run.assert_not_called()

    def test_case_insensitive_match(self):
        """Match must be case-insensitive — Windows paths preserve case
        (e.g. ``...AppData\\Local\\UV\\Tools\\elidia-agent``) and a case-sensitive
        check would miss them. We exercise the lower-cased compare path here
        without monkey-patching ``os.sep``, which would break the whole suite."""
        from elidia_cli import config

        with patch.object(
            config.sys, "prefix", "/HOME/USER/.local/share/UV/Tools/elidia-agent"
        ):
            assert config.is_uv_tool_install() is True

    def test_handles_empty_executable(self):
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/some/unrelated/venv"), \
             patch.object(config.sys, "executable", ""):
            assert config.is_uv_tool_install() is False


# ---------------------------------------------------------------------------
# recommended_update_command_for_method
# ---------------------------------------------------------------------------


class TestRecommendedUpdateCommandForUvTool:
    def test_uv_tool_install_recommends_uv_tool_upgrade(self):
        from elidia_cli import config

        with patch("shutil.which", return_value="/usr/local/bin/uv"), \
             patch.object(config, "is_uv_tool_install", return_value=True):
            cmd = config.recommended_update_command_for_method("pip")
            assert cmd == "uv tool upgrade elidia-agent-cli"

    def test_uv_tool_install_recommends_uv_tool_upgrade_even_without_uv_on_path(self):
        """Recommendation reflects the *install method*, not whether ``uv`` is
        currently on PATH — the user needs to know the right command to run."""
        from elidia_cli import config

        with patch("shutil.which", return_value=None), \
             patch.object(config, "is_uv_tool_install", return_value=True):
            cmd = config.recommended_update_command_for_method("pip")
            assert cmd == "uv tool upgrade elidia-agent-cli"

    def test_uv_pip_install_keeps_legacy_recommendation(self):
        """Existing behavior: uv is on PATH but Elidia is a regular pip install."""
        from elidia_cli import config

        with patch("shutil.which", return_value="/usr/local/bin/uv"), \
             patch.object(config, "is_uv_tool_install", return_value=False):
            cmd = config.recommended_update_command_for_method("pip")
            assert cmd == "uv pip install --upgrade elidia-agent-cli"

    def test_no_uv_falls_back_to_plain_pip(self):
        from elidia_cli import config

        with patch("shutil.which", return_value=None), \
             patch.object(config, "is_uv_tool_install", return_value=False):
            cmd = config.recommended_update_command_for_method("pip")
            assert cmd == "pip install --upgrade elidia-agent-cli"

    def test_recommendation_does_not_spawn_subprocess(self):
        """Computing the recommendation string must be cheap — no ``uv tool list``
        spawn. Copilot review on PR #29703 flagged the prior subprocess hop
        as adding overhead and a multi-second timeout window for what is
        purely a display string."""
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/some/unrelated/venv"), \
             patch.object(config.sys, "executable", "/usr/bin/python3"), \
             patch("shutil.which", return_value="/usr/local/bin/uv"), \
             patch("subprocess.run") as mock_run:
            cmd = config.recommended_update_command_for_method("pip")
            mock_run.assert_not_called()
            assert cmd == "uv pip install --upgrade elidia-agent-cli"


# ---------------------------------------------------------------------------
# _cmd_update_pip subprocess command
# ---------------------------------------------------------------------------


class TestCmdUpdatePipUsesUvTool:
    @patch("subprocess.run")
    def test_runs_uv_tool_upgrade_when_uv_tool_install(self, mock_run):
        """The actual subprocess invocation must switch to ``uv tool upgrade``."""
        from elidia_cli.main import _cmd_update_pip

        mock_run.return_value = subprocess.CompletedProcess(["uv"], 0, stdout="", stderr="")
        with patch("shutil.which", return_value="/usr/local/bin/uv"), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=True):
            _cmd_update_pip(SimpleNamespace())

        assert mock_run.call_args[0][0] == ["/usr/local/bin/uv", "tool", "upgrade", "elidia-agent-cli"]

    @patch("subprocess.run")
    def test_runs_uv_pip_install_when_not_uv_tool(self, mock_run):
        """Existing behavior preserved when uv is present but Elidia isn't a tool install."""
        from elidia_cli.main import _cmd_update_pip

        mock_run.return_value = subprocess.CompletedProcess(["uv"], 0, stdout="", stderr="")
        with patch("shutil.which", return_value="/usr/local/bin/uv"), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=False):
            _cmd_update_pip(SimpleNamespace())

        assert mock_run.call_args[0][0] == [
            "/usr/local/bin/uv",
            "pip",
            "install",
            "--upgrade",
            "elidia-agent-cli",
        ]


# ---------------------------------------------------------------------------
# Managed-env name resolution (the distribution was renamed to
# ``elidia-agent-cli``; an env created before the rename is named
# ``elidia-agent``, and that name is 404 on PyPI, so ``uv tool upgrade`` /
# ``pipx upgrade`` against it can only fail — the update path replaces it with
# a forced install of the current distribution instead)
# ---------------------------------------------------------------------------


class TestManagedEnvNameResolution:
    def test_uv_tool_env_name_reads_current_name_from_prefix(self):
        from elidia_cli import config

        with patch.object(
            config.sys, "prefix", "/home/user/.local/share/uv/tools/elidia-agent-cli"
        ):
            assert config.uv_tool_env_name() == "elidia-agent-cli"

    def test_uv_tool_env_name_reads_legacy_name_from_prefix(self):
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/home/user/.local/share/uv/tools/elidia-agent"):
            assert config.uv_tool_env_name() == "elidia-agent"

    def test_pipx_env_name_reads_name_from_prefix(self):
        from elidia_cli import config

        with patch.object(
            config.sys, "prefix", "/home/user/.local/share/pipx/venvs/elidia-agent-cli"
        ):
            assert config.pipx_env_name() == "elidia-agent-cli"

    def test_unrelated_prefix_yields_none(self):
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/Users/dev/project/.venv"):
            assert config.uv_tool_env_name() is None
            assert config.pipx_env_name() is None

    def test_tools_segment_under_a_non_uv_parent_yields_none(self):
        """``/opt/tools/<dist>`` is not a ``uv tool`` environment."""
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/opt/tools/elidia-agent-cli"):
            assert config.uv_tool_env_name() is None

    def test_earlier_unrelated_tools_segment_does_not_win(self):
        """An unrelated ``tools`` directory earlier in the path must not match."""
        from elidia_cli import config

        with patch.object(
            config.sys,
            "prefix",
            "/srv/tools/elidia-agent/uv/tools/elidia-agent-cli",
        ):
            assert config.uv_tool_env_name() == "elidia-agent-cli"

    def test_deeper_non_matching_marker_fails_closed(self):
        """A deeper marker that names something else must not fall back."""
        from elidia_cli import config

        with patch.object(
            config.sys,
            "prefix",
            "/home/user/.local/pipx/venvs/elidia-agent-cli/some/venvs/other-env",
        ):
            assert config.pipx_env_name() is None

    def test_recommendation_replaces_the_legacy_env(self):
        """A pre-rename uv-tool env cannot be upgraded by its own name."""
        from elidia_cli import config

        with patch.object(config.sys, "prefix", "/home/user/.local/share/uv/tools/elidia-agent"):
            assert (
                config.recommended_update_command_for_method("pip")
                == "uv tool install --force elidia-agent-cli"
            )

    def test_recommendation_names_the_current_env(self):
        from elidia_cli import config

        with patch.object(
            config.sys, "prefix", "/home/user/.local/share/uv/tools/elidia-agent-cli"
        ):
            assert (
                config.recommended_update_command_for_method("pip")
                == "uv tool upgrade elidia-agent-cli"
            )

    @patch("subprocess.run")
    def test_update_replaces_the_legacy_env(self, mock_run, capsys):
        """End-to-end: a pre-rename env is replaced, and the stale launcher it
        leaves behind is named in the hint printed afterwards."""
        from elidia_cli import config
        from elidia_cli.main import _cmd_update_pip

        mock_run.return_value = subprocess.CompletedProcess(["uv"], 0, stdout="", stderr="")
        with patch("shutil.which", return_value="/usr/local/bin/uv"), \
             patch.object(config.sys, "prefix", "/home/user/.local/share/uv/tools/elidia-agent"):
            _cmd_update_pip(SimpleNamespace())

        assert mock_run.call_args[0][0] == [
            "/usr/local/bin/uv",
            "tool",
            "install",
            "--force",
            "elidia-agent-cli",
        ]
        out = capsys.readouterr().out
        assert "uv tool uninstall elidia-agent" in out


# ---------------------------------------------------------------------------
# Remaining _cmd_update_pip branches
# ---------------------------------------------------------------------------


class TestCmdUpdatePipFallbacks:
    @patch("subprocess.run")
    def test_falls_back_to_pip_when_no_uv(self, mock_run):
        from elidia_cli.main import _cmd_update_pip

        mock_run.return_value = subprocess.CompletedProcess(["pip"], 0, stdout="", stderr="")
        with patch("shutil.which", return_value=None), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=False):
            _cmd_update_pip(SimpleNamespace())

        cmd = mock_run.call_args[0][0]
        assert cmd[1:] == ["-m", "pip", "install", "--upgrade", "elidia-agent-cli"]

    @patch("subprocess.run")
    def test_exits_nonzero_on_subprocess_failure(self, mock_run):
        from elidia_cli.main import _cmd_update_pip

        mock_run.return_value = subprocess.CompletedProcess(["uv"], 1, stdout="", stderr="")
        with patch("shutil.which", return_value="/usr/local/bin/uv"), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=True):
            with pytest.raises(SystemExit) as exc_info:
                _cmd_update_pip(SimpleNamespace())
        assert exc_info.value.code == 1

    @patch("subprocess.run")
    def test_uv_tool_install_without_uv_on_path_exits_with_hint(self, mock_run):
        """If the running interpreter looks like a uv-tool install but ``uv`` is
        somehow missing from PATH, surface a clear hint instead of silently
        falling back to ``python -m pip``, which would either fail (no venv)
        or upgrade the wrong copy."""
        from elidia_cli.main import _cmd_update_pip

        with patch("shutil.which", return_value=None), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=True):
            with pytest.raises(SystemExit) as exc_info:
                _cmd_update_pip(SimpleNamespace())
        assert exc_info.value.code == 1
        mock_run.assert_not_called()


# ---------------------------------------------------------------------------
# pipx-managed installs, --system fallback, and VIRTUAL_ENV overlay
# (issue #29700 / #35031 family — consolidated update-path handling)
# ---------------------------------------------------------------------------


class TestCmdUpdatePipInstallLayouts:
    """The uv pip path must adapt to where the running interpreter lives:

    - inside a venv (launcher shim)  -> export VIRTUAL_ENV, no ``--system``
    - bare pip outside any venv      -> add ``--system``, no overlay
    - pipx-managed, current name     -> ``pipx upgrade``
    - pipx-managed, pre-rename name  -> ``pipx install --force`` (the old name
      is 404 on PyPI, so an upgrade against it cannot resolve)
    """

    @patch("subprocess.run")
    def test_pipx_managed_uses_pipx_upgrade(self, mock_run, monkeypatch):
        from elidia_cli import main as hm

        mock_run.return_value = subprocess.CompletedProcess([], 0, stdout="", stderr="")
        monkeypatch.setattr(hm.sys, "prefix", "/home/u/.local/pipx/venvs/elidia-agent-cli")
        monkeypatch.setattr(hm.sys, "base_prefix", "/usr")

        def _which(name):
            return {"uv": "/usr/bin/uv", "pipx": "/usr/bin/pipx"}.get(name)

        with patch("shutil.which", side_effect=_which), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=False):
            hm._cmd_update_pip(SimpleNamespace())

        assert mock_run.call_args[0][0] == ["/usr/bin/pipx", "upgrade", "elidia-agent-cli"]
        # pipx upgrade ignores VIRTUAL_ENV; we must not set it.
        assert "env" not in mock_run.call_args.kwargs

    @patch("subprocess.run")
    def test_pipx_legacy_env_is_replaced(self, mock_run, monkeypatch, capsys):
        """A pipx env created before the rename is replaced, not upgraded."""
        from elidia_cli import main as hm

        mock_run.return_value = subprocess.CompletedProcess([], 0, stdout="", stderr="")
        monkeypatch.setattr(hm.sys, "prefix", "/home/u/.local/pipx/venvs/elidia-agent")
        monkeypatch.setattr(hm.sys, "base_prefix", "/usr")

        def _which(name):
            return {"uv": "/usr/bin/uv", "pipx": "/usr/bin/pipx"}.get(name)

        with patch("shutil.which", side_effect=_which), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=False):
            hm._cmd_update_pip(SimpleNamespace())

        assert mock_run.call_args[0][0] == [
            "/usr/bin/pipx",
            "install",
            "--force",
            "elidia-agent-cli",
        ]
        assert "pipx uninstall elidia-agent" in capsys.readouterr().out

    @patch("subprocess.run")
    def test_pipx_layout_without_pipx_binary_treated_as_venv(
        self, mock_run, monkeypatch
    ):
        from elidia_cli import main as hm

        mock_run.return_value = subprocess.CompletedProcess([], 0, stdout="", stderr="")
        monkeypatch.setattr(hm.sys, "prefix", "/home/u/.local/pipx/venvs/elidia-agent")
        monkeypatch.setattr(hm.sys, "base_prefix", "/usr")

        # pipx layout detected via prefix, but pipx binary missing on PATH.
        def _which(name):
            return "/usr/bin/uv" if name == "uv" else None

        with patch("shutil.which", side_effect=_which), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=False):
            hm._cmd_update_pip(SimpleNamespace())

        # prefix != base_prefix, so this is treated as a venv -> overlay, no --system.
        assert mock_run.call_args[0][0] == [
            "/usr/bin/uv", "pip", "install", "--upgrade", "elidia-agent-cli",
        ]
        assert mock_run.call_args.kwargs["env"]["VIRTUAL_ENV"].endswith("elidia-agent")

    @patch("subprocess.run")
    def test_bare_pip_outside_venv_adds_system(self, mock_run, monkeypatch):
        from elidia_cli import main as hm

        mock_run.return_value = subprocess.CompletedProcess([], 0, stdout="", stderr="")
        # No venv: prefix == base_prefix.
        monkeypatch.setattr(hm.sys, "prefix", "/usr")
        monkeypatch.setattr(hm.sys, "base_prefix", "/usr")

        with patch("shutil.which", return_value="/usr/bin/uv"), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=False):
            hm._cmd_update_pip(SimpleNamespace())

        assert mock_run.call_args[0][0] == [
            "/usr/bin/uv", "pip", "install", "--system", "--upgrade", "elidia-agent-cli",
        ]
        assert "env" not in mock_run.call_args.kwargs

    @patch("subprocess.run")
    def test_venv_exports_virtualenv_and_omits_system(self, mock_run, monkeypatch):
        from elidia_cli import main as hm

        mock_run.return_value = subprocess.CompletedProcess([], 0, stdout="", stderr="")
        monkeypatch.delenv("VIRTUAL_ENV", raising=False)
        monkeypatch.setattr(hm.sys, "prefix", "/home/u/.elidia/elidia-agent/venv")
        monkeypatch.setattr(hm.sys, "base_prefix", "/usr")

        with patch("shutil.which", return_value="/usr/bin/uv"), \
             patch("elidia_cli.config.is_uv_tool_install", return_value=False):
            hm._cmd_update_pip(SimpleNamespace())

        cmd = mock_run.call_args[0][0]
        assert "--system" not in cmd
        assert cmd == ["/usr/bin/uv", "pip", "install", "--upgrade", "elidia-agent-cli"]
        assert mock_run.call_args.kwargs["env"]["VIRTUAL_ENV"] == "/home/u/.elidia/elidia-agent/venv"
