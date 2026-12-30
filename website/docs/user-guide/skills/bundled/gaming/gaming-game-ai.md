---
title: "Game Ai — Design game AI — behaviour trees, pathfinding, state machines, perception, decision-making and NPCs"
sidebar_label: "Game Ai"
description: "Design game AI — behaviour trees, pathfinding, state machines, perception, decision-making and NPCs"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Game Ai

Design game AI — behaviour trees, pathfinding, state machines, perception, decision-making and NPCs.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/gaming/game-ai` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `game-ai`, `ai`, `npc`, `behaviour-tree`, `pathfinding` |
| Related skills | [`gameplay-programming`](/docs/user-guide/skills/bundled/gaming/gaming-gameplay-programming), [`game-testing`](/docs/user-guide/skills/bundled/gaming/gaming-game-testing), [`game-optimization`](/docs/user-guide/skills/optional/gaming/gaming-game-optimization), [`game-mechanics-design`](/docs/user-guide/skills/bundled/gaming/gaming-game-mechanics-design) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Game AI

Game AI makes non-player characters act believably, readably and fairly within a budget. The work is to choose the right decision structure, build perception and navigation, and tune behaviour so players can read intent and exploit it.

Knowledge-only: no software is required.

## When to Use
- Designing NPC behaviour: enemies, allies, companions or crowds.
- Choosing between state machines, behaviour trees, utility or goal-oriented planning.
- Planning perception, senses, navigation and cover or flanking behaviour.
- Debugging AI that looks dumb, unfair or too predictable.

Not for: narrative or dialogue writing (out of scope), engine-specific AI features (use `unity-development` or `unreal-engine-development`), or performance profiling (use `game-optimization`).

## Procedure
1. Define the NPC's role, the fantasy it must sell and the player's counterplay.
2. Write the observable behaviours: idle, alert, search, chase, attack, retreat, talk.
3. Choose the decision model — behaviour tree, utility scoring or planner — and say why.
4. Define perception: sight cones, hearing radii, memory and the reaction delay.
5. Plan navigation: navmesh or graph, path queries, avoidance and cover selection.
6. Set fairness rules: telegraphs, cooldowns, reaction windows and target selection.
7. Budget the AI: update frequency, agent count and worst-case cost.
8. Add debug visualisation for states, perception and paths.

## Pitfalls
- A behaviour tree so deep nobody can read why an NPC did something.
- Perfect instant perception and reaction, which feels unfair.
- Pathfinding recomputed every frame for every agent.
- Unreadable intent, so the player cannot learn the pattern.
- No fallback when a target is unreachable, so the NPC freezes or loops.

## Verification
- Each behaviour maps to a named state or task and is observable in debug view.
- Perception has limits, memory and reaction delay.
- Navigation handles unreachable targets and dynamic obstacles.
- Fairness rules (telegraphs, cooldowns) are specified and tested.
- Worst-case agent cost is budgeted and measured.
