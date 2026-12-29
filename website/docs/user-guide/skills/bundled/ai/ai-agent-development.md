---
title: "Agent Development — Design AI agents — tool use, planning, memory, state and safe autonomous execution"
sidebar_label: "Agent Development"
description: "Design AI agents — tool use, planning, memory, state and safe autonomous execution"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Agent Development

Design AI agents — tool use, planning, memory, state and safe autonomous execution.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/ai/agent-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `agents`, `tool-use`, `planning`, `autonomy` |
| Related skills | [`llm-application-development`](/docs/user-guide/skills/bundled/ai/ai-llm-application-development), [`prompt-engineering`](/docs/user-guide/skills/bundled/ai/ai-prompt-engineering), [`ai-security`](/docs/user-guide/skills/optional/ai/ai-ai-security), [`ai-architecture`](/docs/user-guide/skills/bundled/ai/ai-ai-architecture), [`dspy`](/docs/user-guide/skills/bundled/mlops/mlops-research-dspy) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Agent Development

Agent development is the design of systems where a language model chooses actions, calls tools and works through a task over several steps. The work is mostly in the boundaries: what the agent may do, how it recovers from errors and how its behaviour is evaluated.

Knowledge-only: no software is required.

## When to Use
- Designing an agent that calls tools or external systems to complete a task.
- Defining planning, memory and state for a multi-step workflow.
- Adding guardrails for actions with real side effects.
- Reviewing an agent loop for failure modes and evaluation gaps.

Not for: single-turn LLM features (use `llm-application-development`), prompt wording alone (use `prompt-engineering`), or securing an AI system against attacks (use `ai-security`).

## Procedure
1. Define the task, the tools the agent may use, and the actions that need approval or are forbidden.
2. Write a clear tool contract for each tool: name, inputs, outputs, errors and side effects.
3. Choose the loop: plan-then-act, act-observe-repeat or a graph, and state how it terminates.
4. Define state and memory: what is kept between steps, how it is bounded and when it is cleared.
5. Handle errors explicitly: retries, fallbacks, partial results and when to stop and ask the user.
6. Gate side-effecting actions: confirm before irreversible or costly operations, and log every action.
7. Build an evaluation set of tasks with expected tool calls and outcomes, then run it.
8. Cap iterations, token use and wall-clock time to prevent runaway loops.

## Pitfalls
- Giving the agent broad write or delete permissions without confirmation.
- Unbounded loops that burn tokens without making progress.
- Tool errors that are swallowed so the agent repeats the same failing call.
- Trusting tool output as instructions instead of as data.
- Letting context grow without summarisation or clearing.
- Evaluating only the final answer instead of the actions taken.

## Verification
- Task, allowed tools and forbidden actions are written down.
- Each tool has a contract covering inputs, outputs, errors and side effects.
- Loop termination, iteration and time caps are defined.
- Side-effecting actions require confirmation and are logged.
- An evaluation set with expected tool calls and outcomes was run.
- Error, retry and stop conditions are covered by the evaluation.
