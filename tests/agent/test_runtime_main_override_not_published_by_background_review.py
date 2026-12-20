"""The background-review fork must not repoint the live main runtime.

``run_conversation`` publishes the turn's provider/model through
``agent.auxiliary_client.set_runtime_main()`` so tools that gate on "the active
main model" (vision routing, ``vision_analyze``'s native fast path) see the
live runtime instead of the persisted ``config.yaml`` default.

That override is **process-global**, while the background agent-improvement
review fork runs on its own daemon thread *during* the foreground turn
(``agent/background_review.py::_run_review_in_thread``). Publishing the review
agent's model from that thread clobbers the primary agent's routing for every
auxiliary call made after the review starts.

The observable damage was a set of order-dependent test failures that all
reported the review agent's model: ``test_auxiliary_named_custom_providers``
(x2) and ``test_bedrock_integration`` resolved ``test/model`` instead of the
model their own config declared, whenever an earlier test in the same process
had run a real turn that spawned a review.
"""

import pytest


@pytest.fixture(autouse=True)
def _clean_runtime_override():
    """Leave no runtime override behind for the next test in this process."""
    from agent.auxiliary_client import clear_runtime_main

    clear_runtime_main()
    yield
    clear_runtime_main()


def _fake_response(*_args, **_kwargs):
    from unittest.mock import MagicMock

    choice = MagicMock()
    choice.message.content = "done"
    choice.message.tool_calls = None
    choice.message.refusal = None
    choice.message.reasoning_content = None
    choice.finish_reason = "stop"
    response = MagicMock()
    response.choices = [choice]
    response.usage = MagicMock(prompt_tokens=1, completion_tokens=1, total_tokens=2)
    response.model = "test-model"
    response.id = "test-id"
    return response


def _run_one_turn(*, model: str, write_origin: str):
    """Run a real ``run_conversation`` turn for an agent of the given origin."""
    from unittest.mock import MagicMock, patch

    with patch("run_agent.AIAgent._build_system_prompt", return_value="sys"), \
         patch("run_agent.AIAgent._interruptible_streaming_api_call",
               side_effect=_fake_response), \
         patch("run_agent.AIAgent._interruptible_api_call",
               side_effect=_fake_response):
        from run_agent import AIAgent

        agent = AIAgent(
            model=model,
            api_key="test-key",
            base_url="http://localhost:1234/v1",
            quiet_mode=True,
            skip_memory=True,
            skip_context_files=True,
        )
        agent.client = MagicMock()
        agent._memory_write_origin = write_origin
        agent.run_conversation(user_message="hello", conversation_history=[])


def test_background_review_turn_leaves_the_live_runtime_untouched():
    """A review turn must not overwrite the primary agent's runtime override."""
    import agent.auxiliary_client as ac

    ac.set_runtime_main("openrouter", "primary/live-model",
                        base_url="https://openrouter.ai/api/v1",
                        api_key="sk-primary", api_mode="chat_completions")
    before = (ac._RUNTIME_MAIN_PROVIDER, ac._RUNTIME_MAIN_MODEL,
              ac._RUNTIME_MAIN_BASE_URL, ac._RUNTIME_MAIN_API_MODE)

    _run_one_turn(model="review/model", write_origin="background_review")

    after = (ac._RUNTIME_MAIN_PROVIDER, ac._RUNTIME_MAIN_MODEL,
             ac._RUNTIME_MAIN_BASE_URL, ac._RUNTIME_MAIN_API_MODE)
    assert after == before, (
        "the background review fork repointed the process-global main runtime: "
        f"{before} -> {after}"
    )


def test_foreground_turn_still_publishes_the_live_runtime():
    """Guard the guard: the fork exemption must not disable publishing itself.

    Without this, deleting the ``set_runtime_main`` call entirely would leave
    the test above green while vision routing silently regressed to the stale
    ``config.yaml`` default.
    """
    import agent.auxiliary_client as ac

    ac.clear_runtime_main()

    _run_one_turn(model="foreground/model", write_origin="assistant_tool")

    assert ac._RUNTIME_MAIN_MODEL == "foreground/model", (
        "a normal turn must publish its live model — tools gating on the active "
        "main model would otherwise read the stale config default"
    )
    assert ac._RUNTIME_MAIN_BASE_URL == "http://localhost:1234/v1"
