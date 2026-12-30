---
title: "Game Mechanics Design — Design and tune game mechanics — rules, economy, balance, progression curves and player feedback"
sidebar_label: "Game Mechanics Design"
description: "Design and tune game mechanics — rules, economy, balance, progression curves and player feedback"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Game Mechanics Design

Design and tune game mechanics — rules, economy, balance, progression curves and player feedback.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/gaming/game-mechanics-design` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `mechanics`, `balance`, `economy`, `systems-design` |
| Related skills | [`game-design`](/docs/user-guide/skills/bundled/gaming/gaming-game-design), [`gameplay-programming`](/docs/user-guide/skills/bundled/gaming/gaming-gameplay-programming), [`game-ai`](/docs/user-guide/skills/bundled/gaming/gaming-game-ai), [`game-testing`](/docs/user-guide/skills/bundled/gaming/gaming-game-testing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Game Mechanics Design

A mechanic is a rule the player can learn, predict and exploit. Mechanics design is specifying those rules precisely, then tuning numbers, curves and feedback so the system stays interesting without breaking.

Knowledge-only: no software is required.

## When to Use
- Specifying a mechanic: inputs, state, rules, edge cases and feedback.
- Balancing numbers, costs, drop rates or difficulty curves.
- Designing a progression, crafting or in-game economy system.
- Explaining why a mechanic feels unfair or stale.

Not for: the overall game pitch (use `game-design`), coding the mechanic (use `gameplay-programming`), or AI opponents (use `game-ai`).

## Procedure
1. Write the mechanic as a state machine: states, transitions, triggers and exit conditions.
2. List the verbs, resources and constraints the player manipulates.
3. Define the feedback: visual, audio, haptic and UI signals for every outcome.
4. Set the base numbers, then choose the tuning range and what each number controls.
5. Build the economy on a table: sources, sinks and the intended flow over time.
6. Model difficulty with an explicit curve and the target time-to-kill or success rate.
7. List exploit vectors, degenerate strategies and edge cases, and add a rule for each.
8. State the playtest question each number is meant to answer.

## Pitfalls
- Describing a mechanic with adjectives ("feels snappy") instead of rules and timings.
- Tuning a single number without tracking what it affects elsewhere.
- An economy with more sinks than sources, or vice versa, unnoticed until late.
- Feedback that contradicts the rule, so players learn the wrong lesson.
- Difficulty defined by stat inflation rather than new decisions.

## Verification
- The state machine covers every state and transition, including cancel and edge cases.
- Every outcome has a defined feedback signal.
- Tuning ranges and the affected variables are documented.
- The economy table balances sources and sinks over a stated horizon.
- Exploits and degenerate strategies each have a rule or a test.
