---
name: shader-development
description: "Write and tune game shaders — vertex/fragment, PBR, post-processing, HLSL/GLSL and shader graphs."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [gaming, shader, graphics, rendering, hlsl, glsl]
    related_skills: [unreal-engine-development, unity-development, game-optimization, 3d-animation]
    category: gaming
    requires_toolsets: [terminal]
---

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
