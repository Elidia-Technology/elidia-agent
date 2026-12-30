---
name: csharp-game-programming
description: "Write C# for games — Unity/godot scripting, components, ECS patterns, memory and async patterns."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [gaming, csharp, programming, unity, godot]
    related_skills: [unity-development, gameplay-programming, game-optimization, software-architecture]
    category: gaming
    requires_toolsets: [terminal]
---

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
