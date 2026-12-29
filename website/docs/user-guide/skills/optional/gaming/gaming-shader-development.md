---
title: "Shader Development — Write and tune game shaders — vertex/fragment, PBR, post-processing, HLSL/GLSL and shader graphs"
sidebar_label: "Shader Development"
description: "Write and tune game shaders — vertex/fragment, PBR, post-processing, HLSL/GLSL and shader graphs"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Shader Development

Write and tune game shaders — vertex/fragment, PBR, post-processing, HLSL/GLSL and shader graphs.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/gaming/shader-development` |
| Path | `optional-skills/gaming/shader-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `shader`, `graphics`, `rendering`, `hlsl`, `glsl` |
| Related skills | [`unreal-engine-development`](/docs/user-guide/skills/optional/gaming/gaming-unreal-engine-development), [`unity-development`](/docs/user-guide/skills/optional/gaming/gaming-unity-development), [`game-optimization`](/docs/user-guide/skills/optional/gaming/gaming-game-optimization), [`3d-animation`](/docs/user-guide/skills/optional/media/media-3d-animation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Shader Development

Shaders run on the GPU and define how every surface and effect looks. The work is to write correct, cheap shaders for the target platform, whether in HLSL, GLSL or an engine's shader graph.

A shader compiler or engine must be installed by the user; the agent cannot verify the engine, render pipeline or target GPU profile — confirm with the user before giving tool-specific syntax.

## When to Use
- Writing a custom material, effect or post-processing shader.
- Translating a visual target into PBR parameters and lighting.
- Fixing a shader that looks wrong on some platforms or GPUs.
- Choosing between a shader graph and handwritten shader code.

Not for: art direction of materials (use `environment-design`), GPU performance profiling (use `game-optimization`), or engine project setup (use `unity-development` or `unreal-engine-development`).

## Procedure
1. Confirm the target render pipeline, shader language and platform shader model.
2. Define the material inputs and the intended look before writing code.
3. Work in the correct colour space and pipeline: linear lighting, sRGB textures, tonemapping.
4. Keep the fragment shader cheap: precompute, branch sparingly, avoid dependent texture reads.
5. Use the engine's built-in lighting and PBR functions instead of re-implementing them.
6. Expose parameters for artists and keep magic numbers out of the shader.
7. Check variants, platform defines and shader compilation warnings.

## Pitfalls
- Branching or texture sampling in per-pixel loops that explode overdraw cost.
- Wrong colour space or gamma, making materials look washed out or dark.
- Relying on features missing on mobile or lower shader models.
- Re-implementing engine lighting and missing shadows or reflections.
- Shader variant explosion slowing builds and memory.

## Verification
- The shader compiles for every target platform with no errors.
- Colour space and lighting match the rest of the scene.
- The fragment cost is measured or estimated against the budget.
- Artist parameters are exposed and documented.
- Variants and platform defines are kept to what is needed.
