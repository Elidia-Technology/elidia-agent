---
title: "Unity Development — Build games in Unity — scenes, prefabs, components, scripting, packages, builds and editor tooling"
sidebar_label: "Unity Development"
description: "Build games in Unity — scenes, prefabs, components, scripting, packages, builds and editor tooling"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Unity Development

Build games in Unity — scenes, prefabs, components, scripting, packages, builds and editor tooling.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/gaming/unity-development` |
| Path | `optional-skills/gaming/unity-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `unity`, `engine`, `game-development`, `csharp` |
| Related skills | [`csharp-game-programming`](/docs/user-guide/skills/optional/gaming/gaming-csharp-game-programming), [`gameplay-programming`](/docs/user-guide/skills/bundled/gaming/gaming-gameplay-programming), [`game-physics`](/docs/user-guide/skills/bundled/gaming/gaming-game-physics), [`game-optimization`](/docs/user-guide/skills/optional/gaming/gaming-game-optimization) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Unity Development

Unity is a component-based game engine built around scenes, GameObjects, prefabs and C# scripts. The work is to organise the project, wire components and packages, and produce reliable builds for each target platform.

The Unity editor and its modules must be installed by the user; the agent cannot verify which Unity version, render pipeline or platform modules are installed — confirm with the user before giving version-specific steps.

## When to Use
- Setting up or organising a Unity project, scenes and prefabs.
- Writing C# MonoBehaviours and ScriptableObjects for a feature.
- Configuring packages, render pipeline settings and input.
- Producing a build for a target platform or writing editor tooling.

Not for: language-level C# work (use `csharp-game-programming`), gameplay design (use `gameplay-programming`), or performance work (use `game-optimization`).

## Procedure
1. Confirm the Unity version, render pipeline (Built-in, URP, HDRP) and target platforms.
2. Set the project structure: folders, assembly definitions, scene organisation.
3. Prefer prefabs for reusable objects and ScriptableObjects for data.
4. Write small, focused MonoBehaviours and expose tuning values in the inspector.
5. Configure input through the project's input system, not hard-coded keys.
6. Check import settings, texture compression and asset budgets.
7. Build for each target platform and verify the build runs.

## Pitfalls
- Editing prefabs or scenes in a way that causes merge conflicts across a team.
- Heavy logic in `Update` or per-frame allocations.
- Hard-coded asset paths or magic numbers instead of serialized references.
- Mixing Built-in and URP/HDRP shaders or materials.
- Testing only in the editor, where build-only issues stay hidden.

## Verification
- Project settings match the confirmed version, pipeline and platforms.
- Prefabs and ScriptableObjects are used for reusable and data assets.
- Builds run on each target platform.
- Editor-only and build-only behaviour are both checked.
- Asset budgets and import settings are documented.
