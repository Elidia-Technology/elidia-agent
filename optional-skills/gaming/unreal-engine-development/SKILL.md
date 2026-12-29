---
name: unreal-engine-development
description: "Build games in Unreal Engine — actors, Blueprints, C++, UMG, packaging, plugins and project settings."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [gaming, unreal-engine, engine, game-development, cpp]
    related_skills: [cpp-game-programming, gameplay-programming, shader-development, game-optimization]
    category: gaming
    requires_toolsets: [terminal]
---

# Unreal Engine Development

Unreal Engine organises a game around Actors, Components, Blueprints and C++ modules, with UMG for UI and a content pipeline built for large projects. The work is to choose the Blueprint/C++ split, keep assets organised, and package reliable builds.

The Unreal Editor and the engine source or binary must be installed by the user; the agent cannot verify the engine version, plugins or platform SDKs — confirm with the user before giving version-specific steps.

## When to Use
- Setting up an Unreal project: modules, actors, components and content structure.
- Deciding what belongs in Blueprint and what belongs in C++.
- Building UI with UMG, or configuring input, physics and rendering settings.
- Packaging a build or writing editor and gameplay tooling.

Not for: language-level C++ work (use `cpp-game-programming`), material and shader authoring (use `shader-development`), or performance work (use `game-optimization`).

## Procedure
1. Confirm the engine version, target platforms and packaging configuration.
2. Plan the C++ module structure and the Blueprint/C++ split: C++ for systems, Blueprint for tuning and content.
3. Organise Content by feature and type, with a consistent naming convention.
4. Use Data Assets or Data Tables for tuning values, not hard-coded constants.
5. Build UI with UMG widgets and bind them to gameplay events.
6. Configure project settings: collision channels, input, rendering and cooking.
7. Package for each platform and run the packaged build, not just the editor.

## Pitfalls
- A monolithic Blueprint that nobody can read or merge.
- C++ changes requiring a full recompile when a data change would do.
- Assets in one flat Content folder with no naming convention.
- Editor-only features that fail in a packaged build.
- Ignoring shader compilation and cook times on the target platform.

## Verification
- The C++/Blueprint split is documented and followed.
- Content is organised and named consistently.
- Tuning values come from Data Assets or Data Tables.
- Packaged builds run on each target platform.
- Editor-only and packaged-build behaviour are both tested.
