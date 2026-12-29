---
name: cpp-game-programming
description: "Write C++ for games — Unreal C++, memory ownership, data-oriented design, build systems and hot reload."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [gaming, cpp, programming, unreal, performance]
    related_skills: [unreal-engine-development, gameplay-programming, game-optimization, software-architecture]
    category: gaming
    requires_toolsets: [terminal]
---

# C++ Game Programming

C++ powers Unreal Engine and most custom engines, and game C++ puts a premium on predictable memory, cache-friendly data and fast iteration. The work is to write safe, data-oriented C++ with clear ownership and a working build pipeline.

A C++ compiler, build system and the engine or SDK must be installed by the user; the agent cannot verify the compiler version, platform SDK or build setup — confirm with the user before giving tool-specific steps.

## When to Use
- Writing Unreal C++ classes or custom engine gameplay code.
- Designing data-oriented structures for hot simulation paths.
- Managing memory ownership, lifetime and containers in game code.
- Setting up CMake or Unreal build configuration and hot reload.

Not for: engine project setup (use `unreal-engine-development`), design-level gameplay logic (use `gameplay-programming`), or profiling (use `game-optimization`).

## Procedure
1. Confirm the engine, compiler, C++ standard and target platforms.
2. Decide ownership first: value types, `unique_ptr`, raw non-owning pointers or engine handles.
3. Keep hot data contiguous (struct-of-arrays, flat containers) for cache locality.
4. Prefer explicit, small types and avoid virtual dispatch on hot paths.
5. Use the engine's reflection and build macros where the engine requires them.
6. Keep compile times low with forward declarations and separation of headers.
7. Build, run the game, and check the engine's memory and lifetime warnings.

## Pitfalls
- Raw owning pointers and unclear ownership causing leaks or double frees.
- Pointer-chasing object graphs on hot paths that kill cache performance.
- Template or header bloat causing very slow rebuilds.
- Undefined behaviour from aliasing, uninitialised memory or out-of-bounds access.
- Engine macros used in non-engine code, breaking unit tests.

## Verification
- Ownership of every heap allocation is explicit.
- Hot data layout is documented and cache-friendly.
- The project builds cleanly on each target platform.
- Engine memory and lifetime checks pass in a test run.
- Unit-testable logic compiles outside the engine.
