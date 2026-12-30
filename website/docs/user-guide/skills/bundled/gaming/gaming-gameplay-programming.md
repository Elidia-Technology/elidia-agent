---
title: "Gameplay Programming"
sidebar_label: "Gameplay Programming"
description: "Implement gameplay systems — player controllers, combat, state machines, UI flow and event-driven logic"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Gameplay Programming

Implement gameplay systems — player controllers, combat, state machines, UI flow and event-driven logic.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/gaming/gameplay-programming` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `gameplay`, `programming`, `systems`, `state-machine` |
| Related skills | [`game-physics`](/docs/user-guide/skills/bundled/gaming/gaming-game-physics), [`game-ai`](/docs/user-guide/skills/bundled/gaming/gaming-game-ai), [`multiplayer-architecture`](/docs/user-guide/skills/bundled/gaming/gaming-multiplayer-architecture), [`unity-development`](/docs/user-guide/skills/optional/gaming/gaming-unity-development), [`unreal-engine-development`](/docs/user-guide/skills/optional/gaming/gaming-unreal-engine-development) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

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
