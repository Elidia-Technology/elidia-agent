---
title: "Ai Architecture — Design AI and ML systems — data, training, serving, evaluation and feedback loops"
sidebar_label: "Ai Architecture"
description: "Design AI and ML systems — data, training, serving, evaluation and feedback loops"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Ai Architecture

Design AI and ML systems — data, training, serving, evaluation and feedback loops.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/ai/ai-architecture` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `architecture`, `ml`, `system-design`, `evaluation` |
| Related skills | [`machine-learning-engineering`](/docs/user-guide/skills/optional/ai/ai-machine-learning-engineering), [`deep-learning`](/docs/user-guide/skills/bundled/ai/ai-deep-learning), [`llm-application-development`](/docs/user-guide/skills/bundled/ai/ai-llm-application-development), [`model-optimization`](/docs/user-guide/skills/optional/ai/ai-model-optimization), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# AI Architecture

AI architecture is the set of decisions that shape how a machine-learning system is built and operated: where data comes from, how models are trained and evaluated, how they are served, and how their outputs feed back into the system. A good design makes the quality, cost, latency and safety trade-offs explicit.

Knowledge-only: no software is required.

## When to Use
- Designing a new ML or AI-powered system or a major feature that relies on a model.
- Choosing between training a model, fine-tuning one, or calling a hosted model API.
- Reviewing an existing AI system for evaluation gaps, drift or scaling limits.
- Planning the data, serving and monitoring layers together.

Not for: implementing training or serving pipelines (use `machine-learning-engineering`), designing the model itself (use `deep-learning`), or building an LLM application (use `llm-application-development`).

## Procedure
1. State the task, the users, the expected input and output, and what a wrong answer costs.
2. Rank the quality attributes that matter: accuracy, latency, cost, privacy, safety, maintainability.
3. Decide whether the task needs a trained model, a fine-tuned model or a hosted model API, and record the reason and the fallback.
4. Define the data path: sources, labelling, splits, versioning, access control and retention.
5. Define the training and evaluation plan: offline metrics, a held-out test set, and an online check before rollout.
6. Design the serving path: batch or online, model versioning, fallback behaviour, caching and rate limits.
7. Design the feedback loop: how user outcomes and errors are collected, and how they trigger re-evaluation or retraining.
8. Write the decision record with alternatives rejected and their consequences.

## Pitfalls
- Choosing a model approach before stating the task and the cost of errors.
- Leaking test data into training or tuning.
- Measuring offline accuracy while ignoring online behaviour.
- Designing without a fallback when the model is slow, unavailable or wrong.
- Skipping versioning for data, models and prompts so results cannot be reproduced.
- Ignoring privacy and retention in the data path.

## Verification
- Task, users and error cost are written down.
- Quality attributes are ranked and each has a design decision.
- Data path covers sources, splits, versioning and retention.
- Evaluation includes held-out metrics and a pre-rollout check.
- Serving path defines versioning, fallback and limits.
- The decision record lists alternatives and consequences.
