---
title: "Llm Application Development"
sidebar_label: "Llm Application Development"
description: "Build LLM applications — retrieval, prompting, structured output, evaluation and guardrails"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Llm Application Development

Build LLM applications — retrieval, prompting, structured output, evaluation and guardrails.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/ai/llm-application-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `llm`, `retrieval`, `rag`, `evaluation`, `guardrails` |
| Related skills | [`prompt-engineering`](/docs/user-guide/skills/bundled/ai/ai-prompt-engineering), [`agent-development`](/docs/user-guide/skills/bundled/ai/ai-agent-development), [`ai-architecture`](/docs/user-guide/skills/bundled/ai/ai-ai-architecture), [`evaluating-llms-harness`](/docs/user-guide/skills/bundled/mlops/mlops-evaluation-lm-evaluation-harness), [`qdrant-vector-search`](/docs/user-guide/skills/optional/mlops/mlops-qdrant) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# LLM Application Development

LLM application development is the engineering around a language model: retrieval and context, prompting, structured output, evaluation and guardrails that turn raw model output into a reliable feature.

Knowledge-only: no software is required.

## When to Use
- Designing a retrieval-augmented or tool-using LLM feature.
- Choosing between a prompt, few-shot examples, fine-tuning or retrieval.
- Defining an evaluation set and pass criteria before launch.
- Adding guardrails for unsafe, off-topic or malformed output.

Not for: the model itself (use `deep-learning`), agent loops (use `agent-development`), or prompt wording alone (use `prompt-engineering`).

## Procedure
1. Define the user task, the expected output format and the failure cost.
2. Decide whether the model needs retrieval, tools, fine-tuning or just a prompt, and record why.
3. Build a small evaluation set of real inputs with expected outputs before writing the application.
4. Design retrieval: chunking, embeddings, metadata filters, ranking and how many chunks fit the context.
5. Define the prompt contract: instructions, examples, output schema and what to do when context is missing.
6. Request structured output and validate it against the schema before use; reject or retry on mismatch.
7. Add guardrails: input filters, output checks, citations, rate limits and cost limits.
8. Run the evaluation set, compare variants, and record the pass rate and remaining failures.

## Pitfalls
- Shipping without an evaluation set, so prompt changes cannot be compared.
- Stuffing the context with irrelevant chunks and hoping the model ignores them.
- Trusting the model's structured output without schema validation.
- Assuming a newer model fixes prompt or retrieval defects.
- Letting retrieved text override the system instructions.
- Ignoring token cost and latency per request.

## Verification
- Task and failure cost are stated.
- An evaluation set with expected outputs exists and was run.
- Retrieval settings and context budget are recorded.
- Structured output is validated against a schema.
- Guardrails cover input, output, citations and cost.
- Pass rate and known failures are reported.
