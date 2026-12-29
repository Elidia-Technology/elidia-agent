---
name: synthetic-data-generation
description: "Generate synthetic data — schema, realism, privacy, deduplication and quality validation."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [ai, synthetic-data, privacy, validation, data-quality]
    related_skills: [machine-learning-engineering, deep-learning, ai-security, medical-data-analysis, jupyter-live-kernel]
    category: ai
    requires_toolsets: [terminal]
---

# Synthetic Data Generation

Synthetic data generation creates artificial examples that preserve the statistical properties or structure of real data without exposing the real records. It is used when real data is scarce, sensitive or costly to label.

The source data, generation tool or model and target schema must be provided or made accessible by the user; the agent cannot verify that a dataset, generation model or environment is configured — confirm with the user before generating or validating data.

## When to Use
- Real training data is scarce, imbalanced or contains sensitive records.
- Generating examples for a schema, test set or privacy-preserving release.
- Validating whether generated data is realistic and free of copied real records.
- Augmenting a small dataset and measuring the effect on model quality.

Not for: training pipelines (use `machine-learning-engineering`), model design (use `deep-learning`), or privacy threat modeling (use `ai-security`).

## Procedure
1. Confirm the source data, the permitted use, the target schema and the privacy constraints with the user.
2. Define the schema, the column types, ranges and the relationships the synthetic data must satisfy.
3. Choose the generation method: rule-based, statistical model or generative model, with a stated reason.
4. Generate a sample and inspect it for schema validity, type errors and impossible values.
5. Compare distributions of the synthetic data against the real data and record the gaps.
6. Check for leakage: verify that no synthetic record copies a real record or identifier.
7. Use the synthetic data in a held-out experiment and compare model quality against real-only training.
8. Document the method, seed, source data version and validation results.

## Pitfalls
- Releasing synthetic data that reproduces real records or identifiers.
- Treating a generative model as privacy-safe without a leakage check.
- Ignoring schema constraints and producing impossible values.
- Reporting that synthetic data improves quality without a held-out comparison.
- Using source data whose permitted use does not cover generation.
- Losing reproducibility by not recording the seed and method.

## Verification
- Source data, permitted use and privacy constraints are confirmed with the user.
- Schema and constraints are defined and validated against the sample.
- Distribution comparison against real data is recorded.
- A leakage check found no copied real records or identifiers.
- A held-out comparison against real-only training is recorded.
- Method, seed and source version are documented.
