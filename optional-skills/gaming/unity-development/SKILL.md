---
name: unity-development
description: "Build games in Unity — scenes, prefabs, components, scripting, packages, builds and editor tooling."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [gaming, unity, engine, game-development, csharp]
    related_skills: [csharp-game-programming, gameplay-programming, game-physics, game-optimization]
    category: gaming
    requires_toolsets: [terminal]
---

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
