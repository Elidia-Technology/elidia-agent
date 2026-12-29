---
name: gameplay-programming
description: "Implement gameplay systems — player controllers, combat, state machines, UI flow and event-driven logic."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [gaming, gameplay, programming, systems, state-machine]
    related_skills: [game-physics, game-ai, multiplayer-architecture, unity-development, unreal-engine-development]
    category: gaming
---

# Gameplay Programming

Gameplay programming turns design rules into deterministic, responsive code: input handling, character controllers, combat resolution, state machines and the glue between systems. The work is to make the player feel in control while keeping the simulation predictable and testable.

Knowledge-only: no software is required.

## When to Use
- Implementing a character controller, ability, weapon or interaction.
- Designing a state machine for AI, animation or game flow.
- Wiring events between gameplay systems (damage, inventory, quests).
- Reviewing gameplay code for responsiveness, determinism and coupling.

Not for: engine-specific setup (use `unity-development` or `unreal-engine-development`), physics tuning (use `game-physics`), or AI behaviour trees (use `game-ai`).

## Procedure
1. Restate the mechanic as a state machine and the exact numbers/timings from design.
2. Separate input sampling, decision logic and simulation; decide the fixed tick rate.
3. Implement with data-driven parameters (scriptable objects or data assets), not magic numbers.
4. Make every action interruptible or cancelable per the design's cancel windows.
5. Route communication through events or interfaces to avoid cross-system references.
6. Add deterministic logging for the key state transitions.
7. Write focused tests or scripted scenarios for the edge cases.

## Pitfalls
- Gameplay logic in animation or input callbacks that only fire on some frames.
- Frame-rate-dependent movement or timers; use delta time or fixed ticks.
- Singletons and global state that make systems impossible to test in isolation.
- Damage or death handled in more than one place, so values double-apply.
- Hard-coded tuning numbers scattered across scripts.

## Verification
- The mechanic matches the design's state machine and timings.
- Simulation is fixed-tick and independent of frame rate.
- Tuning values live in data, not in code.
- Cross-system coupling is through defined events or interfaces.
- Edge cases (cancel, death during action, double input) are tested.
