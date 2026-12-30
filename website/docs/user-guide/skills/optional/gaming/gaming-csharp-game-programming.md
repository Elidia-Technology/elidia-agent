---
title: "Csharp Game Programming"
sidebar_label: "Csharp Game Programming"
description: "Write C# for games — Unity/godot scripting, components, ECS patterns, memory and async patterns"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Csharp Game Programming

Write C# for games — Unity/godot scripting, components, ECS patterns, memory and async patterns.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/gaming/csharp-game-programming` |
| Path | `optional-skills/gaming/csharp-game-programming` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `csharp`, `programming`, `unity`, `godot` |
| Related skills | [`unity-development`](/docs/user-guide/skills/optional/gaming/gaming-unity-development), [`gameplay-programming`](/docs/user-guide/skills/bundled/gaming/gaming-gameplay-programming), [`game-optimization`](/docs/user-guide/skills/optional/gaming/gaming-game-optimization), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# C# Game Programming

C# is the default language of Unity and a first-class choice in Godot and MonoGame. The work is to write engine-idiomatic, allocation-aware C# that behaves the same on every frame and every platform.

The .NET SDK or engine toolchain must be installed by the user; the agent cannot verify the SDK version, engine or build setup — confirm with the user before giving tool-specific steps.

## When to Use
- Writing MonoBehaviours, ScriptableObjects or Godot nodes in C#.
- Choosing between MonoBehaviour, DOTS/ECS and plain C# systems.
- Fixing allocations, GC spikes or async issues in game code.
- Structuring game code for testability and reuse across engines.

Not for: engine project setup (use `unity-development`), design-level gameplay logic (use `gameplay-programming`), or profiling (use `game-optimization`).

## Procedure
1. Confirm the engine and .NET/C# version before choosing language features.
2. Separate pure C# logic from engine components so it can be unit-tested.
3. Avoid per-frame allocations: cache components, reuse lists, use structs for hot data.
4. Use `Awake`/`OnEnable`/`Update`/`FixedUpdate` with explicit responsibility per callback.
5. Prefer events or interfaces over direct cross-component references.
6. Keep inspector-exposed fields private with `[SerializeField]`.
7. Use the engine's object pooling and async/coroutine patterns for loading and timers.

## Pitfalls
- `GetComponent` or `Find` called in `Update`.
- LINQ and string concatenation in per-frame code causing GC spikes.
- Coroutines that keep running on destroyed objects.
- Static singletons holding state across scene reloads.
- Using editor-only APIs (e.g. `UnityEditor`) in runtime code.

## Verification
- Engine-independent logic is unit-tested outside the engine.
- Hot-path code has no per-frame allocations.
- Lifecycle callbacks have one clear responsibility each.
- Scene reloads leave no stale state.
- Runtime code does not reference editor-only namespaces.
