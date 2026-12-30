---
name: machine-learning-engineering
description: "ML engineering — data pipelines, training, experiment tracking, deployment and monitoring."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [ai, ml, engineering, pipelines, deployment, monitoring]
    related_skills: [ai-architecture, deep-learning, model-optimization, pytorch-lightning, weights-and-biases]
    category: ai
    requires_toolsets: [terminal]
---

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
