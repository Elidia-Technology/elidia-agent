"""A steer that lands after the last tool batch must still reach the user turn.

`agent/conversation_loop.py` hands an undelivered steer back as
``result["pending_steer"]``. Before this fix nothing in the gateway read that
key, so a message typed on the desktop while a turn was finishing disappeared.
`tui_gateway/server.py::_run_prompt_submit` now chains it the same way the goal
continuation does: re-inject it into whatever turn holds the slot, or run it as
its own turn once the slot is free.
"""

import threading
import time

import pytest

import tui_gateway.server as server


class FakeAgent:
    """Only the surface `_run_prompt_submit` touches."""

    api_mode = "text"
    api_key = ""
    base_url = ""
    model = "fake-model"
    provider = ""

    def __init__(self, result):
        self.calls = []
        # `AIAgent._drain_pending_steer()` empties the stash, so a follow-up
        # turn never reports the same leftover again. Model that by returning
        # the scripted result only for the first turn.
        self.result = result
        self.steers = []

    def run_conversation(self, message, conversation_history=None, stream_callback=None):
        self.calls.append(message)
        if len(self.calls) == 1:
            return self.result
        return {"final_response": "done"}

    def steer(self, text):
        self.steers.append(text)
        return True


def make_session(agent):
    return {
        "agent": agent,
        "attached_images": [],
        "cols": 80,
        "history": [],
        "history_lock": threading.RLock(),
        "history_version": 0,
        "last_active": 0.0,
        "running": True,
        "session_key": "sk-test",
    }


@pytest.fixture
def gateway(monkeypatch):
    """Neutralise every module-level collaborator that needs a live runtime."""
    events = []

    monkeypatch.setattr(server, "_emit", lambda *args, **kwargs: events.append(args))
    monkeypatch.setattr(server, "make_stream_renderer", lambda cols: None)
    monkeypatch.setattr(server, "_set_session_context", lambda key: [])
    monkeypatch.setattr(server, "_clear_session_context", lambda tokens: None)
    monkeypatch.setattr(server, "_session_cwd", lambda session: "/tmp")
    monkeypatch.setattr(server, "_register_session_cwd", lambda session: None)
    monkeypatch.setattr(server, "_sync_session_key_after_compress", lambda *a, **k: None)
    monkeypatch.setattr(server, "_get_usage", lambda agent: {})
    monkeypatch.setattr(server, "_session_info", lambda agent, session: {})
    monkeypatch.setattr(server, "render_message", lambda text, cols: "")
    monkeypatch.setattr(server, "_load_cfg", lambda: {})
    monkeypatch.setattr(server, "_get_db", lambda: None)
    # Auto-title spawns a daemon thread that resolves a provider of its own.
    # Left running it outlives the test and lands inside the next test's
    # mocks (it broke test_make_agent_provider's `assert_called_once`), so
    # keep this test hermetic.
    monkeypatch.setattr("agent.title_generator.maybe_auto_title", lambda *a, **k: None)

    class InactiveGoalManager:
        def __init__(self, **_kwargs):
            pass

        def is_active(self):
            return False

    monkeypatch.setattr("elidia_cli.goals.GoalManager", InactiveGoalManager)

    return events


def wait_for(predicate, timeout=5.0):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(0.01)
    return predicate()


def test_late_steer_runs_as_the_next_turn_when_the_slot_is_free(gateway):
    agent = FakeAgent({"final_response": "done", "pending_steer": "also do this"})
    session = make_session(agent)

    server._run_prompt_submit(1, "sid-1", session, "first request")

    assert wait_for(lambda: len(agent.calls) == 2), agent.calls
    assert agent.calls == ["first request", "also do this"]
    # The turn was over, so there was nothing to steer into.
    assert agent.steers == []


def test_late_steer_is_reinjected_when_another_turn_took_the_slot(gateway, monkeypatch):
    agent = FakeAgent({"final_response": "done", "pending_steer": "also do this"})
    session = make_session(agent)

    def racing_prompt_grabbed_the_slot(agent_, session_):
        # `session.info` is emitted in the finally, right after running=False —
        # exactly the window in which a racing prompt.submit can claim the slot.
        with session_["history_lock"]:
            session_["running"] = True
        return {}

    monkeypatch.setattr(server, "_session_info", racing_prompt_grabbed_the_slot)

    server._run_prompt_submit(1, "sid-1", session, "first request")

    assert wait_for(lambda: agent.steers == ["also do this"]), agent.steers
    assert agent.calls == ["first request"]


def test_no_followup_turn_without_a_pending_steer(gateway):
    agent = FakeAgent({"final_response": "done"})
    session = make_session(agent)

    server._run_prompt_submit(1, "sid-1", session, "first request")

    assert wait_for(lambda: len(agent.calls) == 1)
    time.sleep(0.2)
    assert agent.calls == ["first request"]
    assert agent.steers == []


def test_blank_pending_steer_is_ignored(gateway):
    agent = FakeAgent({"final_response": "done", "pending_steer": "   \n"})
    session = make_session(agent)

    server._run_prompt_submit(1, "sid-1", session, "first request")

    assert wait_for(lambda: len(agent.calls) == 1)
    time.sleep(0.2)
    assert agent.calls == ["first request"]
    assert agent.steers == []
