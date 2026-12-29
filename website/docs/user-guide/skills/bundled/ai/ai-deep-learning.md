---
title: "Deep Learning — Design and train deep neural networks — architectures, loss, training and debugging"
sidebar_label: "Deep Learning"
description: "Design and train deep neural networks — architectures, loss, training and debugging"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Deep Learning

Design and train deep neural networks — architectures, loss, training and debugging.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/ai/deep-learning` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `deep-learning`, `neural-networks`, `training`, `pytorch` |
| Related skills | [`machine-learning-engineering`](/docs/user-guide/skills/optional/ai/ai-machine-learning-engineering), [`ai-architecture`](/docs/user-guide/skills/bundled/ai/ai-ai-architecture), [`model-optimization`](/docs/user-guide/skills/optional/ai/ai-model-optimization), [`quantization`](/docs/user-guide/skills/optional/ai/ai-quantization), [`pytorch-lightning`](/docs/user-guide/skills/optional/mlops/mlops-pytorch-lightning) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Deep Learning

Deep learning covers the design, training and diagnosis of neural networks: choosing an architecture for the task, defining the loss and optimiser, managing data and regularisation, and debugging when training does not converge.

Knowledge-only: no software is required.

## When to Use
- Selecting or adapting an architecture for a vision, language or tabular task.
- Diagnosing training that diverges, overfits or stalls.
- Planning loss functions, optimisers, schedules and regularisation.
- Reviewing a training run's metrics and data pipeline.

Not for: production pipelines and serving (use `machine-learning-engineering`), inference speedups (use `model-optimization`), or low-precision formats (use `quantization`).

## Procedure
1. Define the task, the input and output shapes, and the metric that will judge success.
2. Check the data: volume, class balance, label quality, leakage and splits.
3. Choose an architecture that fits the task and data size, and record the baseline it must beat.
4. Pick the loss, optimiser, learning-rate schedule and regularisation with a stated reason.
5. Start with a small overfit run on a tiny subset to confirm the model can learn the task.
6. Train on the full set while watching train and validation metrics for divergence or overfitting.
7. Use learning-rate sweeps, gradient clipping and normalisation only when the run needs them.
8. Evaluate on a held-out test set and compare against the baseline; save the config and seed.

## Pitfalls
- Data leakage across train, validation and test splits.
- Evaluating on the validation set so often it becomes a training target.
- Blaming the architecture when the labels or preprocessing are wrong.
- Comparing runs with different data, seeds or metrics.
- Leaving out the random seed so results cannot be reproduced.
- Ignoring class imbalance and reporting accuracy alone.

## Verification
- Task, metric and baseline are stated before training.
- Data splits and leakage checks are recorded.
- A small overfit run confirmed the model can learn the task.
- Loss, optimiser and schedule are documented with their reasons.
- Final metrics come from a held-out test set.
- Seed, config and data version are saved for reproduction.
