---
title: "Aiutils Video Generation"
sidebar_label: "Aiutils Video Generation"
description: "Generate video through the AiUtils Developer API — model selection, cost confirmation, and asynchronous collection"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Aiutils Video Generation

Generate video through the AiUtils Developer API — model selection, cost confirmation, and asynchronous collection.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/aiutils/aiutils-video-generation` |
| Version | `1.0.0` |
| Author | Elidia Agent |
| License | MIT |
| Platforms | linux, macos, windows |
| Tags | `video`, `generation`, `media`, `aiutils`, `dt` |
| Related skills | [`aiutils-image-generation`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-image-generation), [`aiutils-audio-generation`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-audio-generation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Video generation (AiUtils)

Produce video from a text prompt or a source image, billed in DT.

## When to use this skill

The user wants moving output: "make a video", "animate this image", "a 5-second clip of…".

## How to work

1. `aiutils_model_for_task` with `task_kind: video_generation` for ranked candidates.
2. `aiutils_model_info` for the chosen model's `input_schema`. Video models vary far more than image models — duration limits, frame rates, aspect ratios and whether an input image is accepted all differ. Read the schema; do not assume.
3. `aiutils_estimate`, then **state the cost**. Video is the most expensive category on the platform; a user surprised by the bill has been failed.
4. `aiutils_generate`, then poll `aiutils_generation_get`.

## Cost discipline

Video generation is materially more expensive than image, and cost usually scales with duration and resolution. Two habits follow:

- **Confirm before rendering long or high-resolution output.** Say the estimate and wait, rather than assuming a request for "a video" licenses the most expensive interpretation.
- **Suggest a short test render first** when the user is iterating on a prompt. One cheap pass to check the direction beats three expensive ones.

## Failure modes worth naming

- **Duration exceeds the model's limit** — the schema states the maximum; propose the nearest valid value rather than silently truncating.
- **Source image rejected** — image-to-video models often constrain dimensions or aspect ratio.
- **Long processing** — video takes minutes, not seconds. Keep polling; never launch a second generation, which bills twice.
