"""session.interrupt must hand back a steer it is about to discard.

A steer is only a stash (`AIAgent._pending_steer`) until the agent loop drains
it at its next tool batch. `AIAgent.interrupt()` → `clear_interrupt()`
deliberately drops whatever is still stashed, because "the steer was meant for
the agent's next tool-call iteration, which will no longer happen". The client
has already told the user "Delivered to the running turn" and cleared the
composer, so without this the text is silently lost — a regression against the
old durable queue. `session.interrupt` therefore reports it as `pending_steer`
and the desktop re-queues it.
"""

import threading

import pytest

import tui_gateway.server as server


class FakeAgent:
    """Only the surface `session.interrupt` touches."""

    def __init__(self, pending_steer=None):
        self._pending_steer = pending_steer
        self._pending_steer_lock = threading.Lock()
        self.interrupted = False

    def interrupt(self):
        self.interrupted = True
        # Mirrors AIAgent.clear_interrupt(): the hard stop drops the stash.
        self._pending_steer = None


@pytest.fixture
def session_on(monkeypatch):
    """Register a fake session and keep the handler's collaborators inert."""

    def install(agent):
        session = {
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
        monkeypatch.setitem(server._sessions, "sid-interrupt", session)
        monkeypatch.setattr(server, "_clear_pending", lambda sid=None: None)
        return session

    return install


def interrupt(rid="req-1"):
    return server.dispatch(
        {
            "id": rid,
            "method": "session.interrupt",
            "params": {"session_id": "sid-interrupt"},
        }
    )


def test_interrupt_returns_the_steer_it_is_about_to_drop(session_on):
    agent = FakeAgent("also fix the tests")
    session_on(agent)

    resp = interrupt()

    assert "error" not in resp, resp
    assert resp["result"] == {"status": "interrupted", "pending_steer": "also fix the tests"}
    # Read before interrupt(), so the slot the agent cleared no longer holds it.
    assert agent.interrupted is True
    assert agent._pending_steer is None


def test_no_pending_steer_reports_null(session_on):
    agent = FakeAgent()
    session_on(agent)

    resp = interrupt()

    assert resp["result"]["status"] == "interrupted"
    assert resp["result"]["pending_steer"] is None


def test_blank_pending_steer_reports_null(session_on):
    agent = FakeAgent("   \n")
    session_on(agent)

    assert interrupt()["result"]["pending_steer"] is None


def test_non_string_pending_steer_reports_null(session_on):
    # Defensive: the slot is ours, but never hand a non-str to the client.
    agent = FakeAgent(["not", "a", "string"])
    session_on(agent)

    assert interrupt()["result"]["pending_steer"] is None


def test_agent_without_a_steer_slot_reports_null(session_on):
    agent = FakeAgent()
    del agent._pending_steer
    session_on(agent)

    assert interrupt()["result"]["pending_steer"] is None


def test_unknown_session_still_errors(monkeypatch):
    monkeypatch.setattr(server, "_clear_pending", lambda sid=None: None)

    resp = server.dispatch(
        {
            "id": "req-unknown",
            "method": "session.interrupt",
            "params": {"session_id": "sid-does-not-exist"},
        }
    )

    assert resp["error"]["code"] == 4001, resp
