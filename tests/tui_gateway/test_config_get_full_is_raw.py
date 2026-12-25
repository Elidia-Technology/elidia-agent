"""``config.get full`` must hand back the user's RAW config, never the merged one.

The desktop picks its busy-input default from this payload. The merged
``/api/config`` always carries ``display.busy_input_mode`` because
``DEFAULT_CONFIG`` sets it to ``interrupt`` and ``_load_config_impl`` deep-merges
that in — so an unset key is indistinguishable from an explicit ``interrupt``
and a surface with its own default could never apply it. ``_load_cfg()`` reads
``config.yaml`` without merging, which is what keeps "unset" observable; the
TUI has relied on exactly that since its ``queue`` default.

These tests pin both halves of the contract: the raw read does not inject the
framework default, and the merged read does. If either changes, the desktop's
resolution silently flips to ``interrupt``.
"""

import yaml

import pytest

import tui_gateway.server as server
from elidia_cli import config as elidia_config


def _write(home, payload):
    (home / "config.yaml").write_text(yaml.safe_dump(payload), encoding="utf-8")


@pytest.fixture
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("ELIDIA_HOME", str(tmp_path))
    monkeypatch.setattr(server, "_elidia_home", tmp_path)
    # The gateway memoises config.yaml on (path, mtime). A fresh tmp dir is
    # always a miss, but reset anyway so no earlier test can leak in.
    monkeypatch.setattr(server, "_cfg_cache", None)
    monkeypatch.setattr(server, "_cfg_mtime", None)
    monkeypatch.setattr(server, "_cfg_path", None)
    return tmp_path


def _full():
    response = server.handle_request(
        {"jsonrpc": "2.0", "id": 1, "method": "config.get", "params": {"key": "full"}}
    )

    assert "error" not in response, response

    return response["result"]["config"]


def test_unset_busy_mode_is_absent_from_the_raw_config(home):
    _write(home, {"model": {"default": "test-model"}})

    display = _full().get("display") or {}

    assert "busy_input_mode" not in display


def test_merged_config_still_injects_the_framework_default(home):
    """The divergence the desktop works around, proved end to end."""

    _write(home, {"model": {"default": "test-model"}})

    merged = elidia_config.load_config()

    assert merged["display"]["busy_input_mode"] == "interrupt"
    assert elidia_config.DEFAULT_CONFIG["display"]["busy_input_mode"] == "interrupt"


def test_explicit_value_survives_in_the_raw_config(home):
    _write(home, {"display": {"busy_input_mode": "steer"}})

    assert _full()["display"]["busy_input_mode"] == "steer"
