---
title: "Quantization — Quantize models — precision formats, calibration, accuracy checks and runtime support"
sidebar_label: "Quantization"
description: "Quantize models — precision formats, calibration, accuracy checks and runtime support"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Quantization

Quantize models — precision formats, calibration, accuracy checks and runtime support.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/ai/quantization` |
| Path | `optional-skills/ai/quantization` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `ai`, `quantization`, `precision`, `inference`, `memory` |
| Related skills | [`model-optimization`](/docs/user-guide/skills/optional/ai/ai-model-optimization), [`machine-learning-engineering`](/docs/user-guide/skills/optional/ai/ai-machine-learning-engineering), [`deep-learning`](/docs/user-guide/skills/bundled/ai/ai-deep-learning), [`llama-cpp`](/docs/user-guide/skills/bundled/mlops/mlops-inference-llama-cpp), [`tensorrt-llm`](/docs/user-guide/skills/optional/mlops/mlops-tensorrt-llm) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Quantization

Quantization reduces the numeric precision of model weights and activations to shrink memory use and speed up inference. The work is choosing a format the target runtime supports and proving that the quality loss stays within the task's tolerance.

Model weights, the calibration dataset, the target runtime and the evaluation set must be provided or made accessible by the user; the agent cannot verify that a model, dataset or runtime is present or compatible — confirm with the user before converting or benchmarking.

## When to Use
- A model does not fit in memory or misses its latency budget at full precision.
- Choosing between post-training quantization and quantization-aware training.
- Selecting a format the target runtime actually supports.
- Verifying that a quantized model keeps the task quality.

Not for: speedups that are not precision changes (use `model-optimization`), training pipelines (use `machine-learning-engineering`), or general model design (use `deep-learning`).

## Procedure
1. Confirm the model, the target runtime and hardware, and the accuracy tolerance with the user.
2. Choose a precision format the runtime supports, and record why the alternatives were rejected.
3. For post-training quantization, prepare a representative calibration set from the real input distribution.
4. Convert the weights and record the method, settings and resulting size.
5. Run the task evaluation on the quantized model and compare against the full-precision baseline.
6. Test edge cases: long inputs, rare classes and inputs near the calibration distribution's edges.
7. Measure latency and memory on the target hardware, not only on a development machine.
8. Keep the full-precision model available as a fallback and document how to revert.

## Pitfalls
- Calibrating on a dataset that does not match the real input distribution.
- Reporting memory savings without measuring task quality.
- Choosing a format the target runtime or hardware cannot execute.
- Benchmarking on a different device from the deployment target.
- Ignoring accuracy loss on rare classes or long sequences.
- Overwriting the original weights so the baseline cannot be re-evaluated.

## Verification
- Target runtime, hardware and accuracy tolerance are confirmed with the user.
- The precision format and calibration set are recorded.
- The quantized model was evaluated against the full-precision baseline.
- Edge cases were tested.
- Latency and memory were measured on the target hardware.
- The full-precision fallback is preserved and revert steps are documented.
