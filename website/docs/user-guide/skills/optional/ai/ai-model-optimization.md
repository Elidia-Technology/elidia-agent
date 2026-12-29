---
title: "Model Optimization — Optimize model inference — batching, caching, compilation, distillation and latency budgets"
sidebar_label: "Model Optimization"
description: "Optimize model inference — batching, caching, compilation, distillation and latency budgets"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Model Optimization

Optimize model inference — batching, caching, compilation, distillation and latency budgets.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/ai/model-optimization` |
| Path | `optional-skills/ai/model-optimization` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `inference`, `optimization`, `latency`, `serving` |
| Related skills | [`quantization`](/docs/user-guide/skills/optional/ai/ai-quantization), [`machine-learning-engineering`](/docs/user-guide/skills/optional/ai/ai-machine-learning-engineering), [`deep-learning`](/docs/user-guide/skills/bundled/ai/ai-deep-learning), [`serving-llms-vllm`](/docs/user-guide/skills/bundled/mlops/mlops-inference-vllm), [`tensorrt-llm`](/docs/user-guide/skills/optional/mlops/mlops-tensorrt-llm) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Model Optimization

Model optimization makes inference faster, smaller and cheaper without losing the accuracy the task needs: batching, caching, compilation, distillation, pruning and hardware-aware kernels.

Profiling tools, model runtimes and target hardware (GPU, CPU, accelerator) must be provided or made accessible by the user; the agent cannot verify that a model, runtime or benchmark environment is configured — confirm with the user before measuring or changing settings.

## When to Use
- A model is too slow, too expensive or too large for its deployment target.
- Profiling inference to find where latency or memory is spent.
- Choosing between batching, caching, compilation, distillation or pruning.
- Setting a latency and cost budget and verifying a change against it.

Not for: precision reduction (use `quantization`), training pipelines (use `machine-learning-engineering`), or general model design (use `deep-learning`).

## Procedure
1. Confirm the target hardware, runtime, batch size and latency or cost budget with the user.
2. Measure a baseline: latency, throughput, memory and accuracy on a fixed input set.
3. Profile to find the bottleneck: preprocessing, model execution, memory transfer or network.
4. Apply one change at a time: batching, KV or response caching, compilation, distillation or pruning.
5. Re-measure on the same input set and compare against the baseline budget.
6. Re-run the accuracy evaluation to confirm the task quality is unchanged.
7. Keep the change behind a flag with the previous path available as fallback.
8. Record the measurements, hardware and settings so the result can be reproduced.

## Pitfalls
- Optimising without a baseline measurement or a target budget.
- Changing several optimisations at once so the effect cannot be attributed.
- Measuring speed on a warm cache and reporting it as steady-state.
- Losing accuracy or robustness without re-running the evaluation.
- Assuming a runtime feature exists on the target hardware.
- Ignoring memory transfer and preprocessing time in latency totals.

## Verification
- Target hardware, runtime and budget are confirmed with the user.
- Baseline and optimised measurements use the same input set.
- The bottleneck was identified by profiling.
- Accuracy was re-evaluated after the change.
- A fallback path and flag exist for the optimisation.
- Measurements, settings and hardware are recorded.
