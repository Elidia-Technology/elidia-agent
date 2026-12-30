---
name: game-physics
description: "Tune game physics — collisions, rigid bodies, character movement, physics budgets and feel."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [gaming, physics, collision, movement, simulation]
    related_skills: [gameplay-programming, game-optimization, game-testing, game-mechanics-design]
    category: gaming
---

# Game Physics

Game physics makes movement, collisions and interactions feel solid and fair without costing too much. The work is to choose what should be physically simulated and what should be faked, tune collision and movement, and keep the simulation stable at the target tick rate.

Knowledge-only: no software is required.

## When to Use
- Tuning character movement, gravity, jumping and air control.
- Setting up collision layers, triggers and physics materials.
- Deciding which objects are simulated, kinematic or animated.
- Fixing jitter, tunneling, sticking or unstable stacks.

Not for: coding the movement controller (use `gameplay-programming`), performance profiling (use `game-optimization`), or engine physics setup (use `unity-development` or `unreal-engine-development`).

## Procedure
1. Decide the goal for each interaction: real simulation or scripted illusion.
2. Set the fixed physics tick rate and the collision matrix by layer.
3. Define the character controller separately from rigid-body physics when needed.
4. Tune gravity, jump height, air control, acceleration and friction with numbers.
5. Choose collision shapes: primitives over meshes, simplified compound shapes.
6. Set sleep thresholds, interpolation and continuous collision for fast objects.
7. Budget the number of active bodies and test the worst case.

## Pitfalls
- Mesh colliders on dynamic objects — slow and unstable.
- Physics tick rate changing at different frame rates.
- Character movement driven by rigid-body forces, which feels floaty.
- Fast projectiles tunneling through thin walls without continuous collision.
- Stacked objects exploding or jittering because of too much restitution.

## Verification
- Each simulated interaction has a stated goal (real vs. faked).
- Collision layers and tick rate are defined and consistent.
- Movement numbers are documented and reproducible.
- Colliders use simple shapes and the worst-case body count is measured.
- Stability tests (stacks, fast objects, corners) pass.
