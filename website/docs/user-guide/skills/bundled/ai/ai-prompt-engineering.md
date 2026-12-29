---
title: "Prompt Engineering — Write and evaluate prompts — instructions, examples, structured output and testing"
sidebar_label: "Prompt Engineering"
description: "Write and evaluate prompts — instructions, examples, structured output and testing"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Prompt Engineering

Write and evaluate prompts — instructions, examples, structured output and testing.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/ai/prompt-engineering` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `prompting`, `instructions`, `evaluation`, `structured-output` |
| Related skills | [`llm-application-development`](/docs/user-guide/skills/bundled/ai/ai-llm-application-development), [`agent-development`](/docs/user-guide/skills/bundled/ai/ai-agent-development), [`natural-language-processing`](/docs/user-guide/skills/bundled/ai/ai-natural-language-processing), [`dspy`](/docs/user-guide/skills/bundled/mlops/mlops-research-dspy), [`instructor`](/docs/user-guide/skills/optional/mlops/mlops-instructor) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Prompt Engineering

Prompt engineering is the practice of writing instructions, examples and output contracts for a language model so that its behaviour is predictable and can be tested.

Knowledge-only: no software is required.

## When to Use
- Writing a system prompt or task prompt for an LLM feature.
- Turning a vague request into an instruction with a clear output format.
- Comparing prompt variants with a small evaluation set.
- Debugging a prompt that is inconsistent, verbose or ignores constraints.

Not for: the application around the model (use `llm-application-development`), agent loops (use `agent-development`), or model training (use `deep-learning`).

## Procedure
1. State the task, the audience, the inputs and the exact output format wanted.
2. Write the role and goal first, then the constraints, then the examples, then the output schema.
3. Give one or two examples that show the hard cases rather than easy ones.
4. Tell the model what to do when information is missing or the request is out of scope.
5. Ask for structured output and define every field, type and allowed value.
6. Test the prompt on a fixed set of inputs, including edge cases and bad input.
7. Change one thing at a time, compare results on the same set and keep the version that wins.
8. Record the final prompt, its version and the evaluation results alongside the code.

## Pitfalls
- Stacking contradictory instructions and hoping the model resolves them.
- Writing long prose rules where a short example would be clearer.
- Changing several things at once so the improvement cannot be attributed.
- Testing only on happy-path inputs.
- Assuming a prompt that works on one model works on another.
- Leaving the prompt untracked so a regression cannot be traced.

## Verification
- Task, audience and output format are stated.
- Constraints, examples and output schema are present and consistent.
- Missing-information and out-of-scope behaviour is defined.
- The prompt was run on a fixed evaluation set including edge cases.
- The final prompt and its evaluation results are recorded and versioned.
