---
title: "Machine Learning Engineering — ML engineering — data pipelines, training, experiment tracking, deployment and monitoring"
sidebar_label: "Machine Learning Engineering"
description: "ML engineering — data pipelines, training, experiment tracking, deployment and monitoring"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Machine Learning Engineering

ML engineering — data pipelines, training, experiment tracking, deployment and monitoring.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/ai/machine-learning-engineering` |
| Path | `optional-skills/ai/machine-learning-engineering` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `ml`, `engineering`, `pipelines`, `deployment`, `monitoring` |
| Related skills | [`ai-architecture`](/docs/user-guide/skills/bundled/ai/ai-ai-architecture), [`deep-learning`](/docs/user-guide/skills/bundled/ai/ai-deep-learning), [`model-optimization`](/docs/user-guide/skills/optional/ai/ai-model-optimization), [`pytorch-lightning`](/docs/user-guide/skills/optional/mlops/mlops-pytorch-lightning), [`weights-and-biases`](/docs/user-guide/skills/bundled/mlops/mlops-evaluation-weights-and-biases) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Machine Learning Engineering

Machine learning engineering turns a model into a reliable, repeatable system: versioned data, reproducible training, experiment tracking, deployment and monitoring.

Training, serving and experiment-tracking environments (Python, PyTorch, tracking tools, GPU or CPU) must be provided or made accessible by the user; the agent cannot verify that a dataset, environment, GPU or service is configured or complete — confirm with the user before giving environment-specific steps.

## When to Use
- Building or reviewing a training pipeline, data processing or model deployment.
- Setting up experiment tracking, model versioning or reproduction.
- Deploying a model and monitoring its quality and drift.
- Troubleshooting a pipeline that is slow, irreproducible or failing.

Not for: model design (use `deep-learning`), inference optimisation (use `model-optimization`), or low-precision formats (use `quantization`).

## Procedure
1. Confirm the data source, environment, compute and target serving constraint with the user.
2. Make the data pipeline reproducible: versioned inputs, deterministic splits, recorded transformations.
3. Configure the training run: config file, seed, checkpoints and logging of metrics and artifacts.
4. Track experiments with a fixed naming scheme and compare runs on the same evaluation set.
5. Package the model with its preprocessing, environment and inference contract.
6. Deploy behind a health check with versioning, rollback and resource limits.
7. Monitor input drift, output quality, latency and errors, and define alert thresholds.
8. Retrain only against a recorded trigger and re-run evaluation before promotion.

## Pitfalls
- Training runs that cannot be reproduced because data, config or seed were not recorded.
- Preprocessing applied in training but not at inference, or vice versa.
- Deploying without rollback or a versioned model artifact.
- Monitoring uptime but not input drift or output quality.
- Retraining on unvalidated data after a silent pipeline failure.
- Running compute or paid API calls without checking the user's budget and environment.

## Verification
- Data, config, seed and environment are recorded for the run.
- Experiment metrics are compared on one evaluation set.
- The deployed package includes preprocessing and an inference contract.
- Health check, rollback and resource limits are defined.
- Monitoring covers drift, quality, latency and errors.
- Retraining triggers and promotion checks are documented.
