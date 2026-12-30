---
title: "Game Optimization"
sidebar_label: "Game Optimization"
description: "Optimize games — frame-time profiling, CPU/GPU budgets, memory, draw calls, loading and platform targets"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Game Optimization

Optimize games — frame-time profiling, CPU/GPU budgets, memory, draw calls, loading and platform targets.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/gaming/game-optimization` |
| Path | `optional-skills/gaming/game-optimization` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `optimization`, `performance`, `profiling`, `memory` |
| Related skills | [`game-testing`](/docs/user-guide/skills/bundled/gaming/gaming-game-testing), [`gameplay-programming`](/docs/user-guide/skills/bundled/gaming/gaming-gameplay-programming), [`shader-development`](/docs/user-guide/skills/optional/gaming/gaming-shader-development), [`unity-development`](/docs/user-guide/skills/optional/gaming/gaming-unity-development) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Game Optimization

Game optimization is finding where frame time, memory or load time is actually spent and reducing it to hit a target frame rate on the weakest supported hardware. The work is to measure first, budget per frame, and fix the real bottleneck.

A profiler or engine must be installed by the user; the agent cannot verify which profiler, engine build or target hardware is available — confirm with the user before giving tool-specific commands.

## When to Use
- Hitting a target frame rate or frame-time budget on a platform.
- Reducing memory use, load times or build size.
- Finding the cause of frame spikes or hitches.
- Planning performance budgets before content is produced.

Not for: writing the optimization code (use `gameplay-programming`), shader authoring (use `shader-development`), or QA coverage (use `game-testing`).

## Procedure
1. Define the target hardware, resolution, frame rate and per-frame budget (ms).
2. Measure the worst-case scene with the engine profiler, not by eye.
3. Break down frame time: CPU game logic, physics, rendering, UI, audio.
4. Find the top cost in each category and attack the largest first.
5. For rendering, check draw calls, overdraw, batching and LODs.
6. For memory, check asset residency, streaming and uncompressed textures.
7. Fix, re-measure, and confirm the frame time actually dropped.
8. Track budgets per feature so regressions are caught.

## Pitfalls
- Optimizing by guess without measuring the worst-case scene.
- Micro-optimizing code while the GPU or draw calls dominate.
- Measuring on a developer machine far above the minimum spec.
- Hiding costs in a different frame instead of removing them.
- Fixing one spike and shipping new ones in later content.

## Verification
- The target hardware, resolution and frame budget are stated.
- Before/after measurements come from the same scene and profiler.
- The dominant bottleneck was identified before the fix.
- Memory and load-time figures are recorded for the target hardware.
- Per-feature budgets are tracked to catch regressions.
