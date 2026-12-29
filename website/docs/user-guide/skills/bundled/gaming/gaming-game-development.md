---
title: "Game Development — Plan and run game production — architecture, tooling, pipelines, milestones and team workflow"
sidebar_label: "Game Development"
description: "Plan and run game production — architecture, tooling, pipelines, milestones and team workflow"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Game Development

Plan and run game production — architecture, tooling, pipelines, milestones and team workflow.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/gaming/game-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `game-development`, `production`, `architecture`, `pipeline` |
| Related skills | [`gameplay-programming`](/docs/user-guide/skills/bundled/gaming/gaming-gameplay-programming), [`game-testing`](/docs/user-guide/skills/bundled/gaming/gaming-game-testing), [`multiplayer-architecture`](/docs/user-guide/skills/bundled/gaming/gaming-multiplayer-architecture), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Game Development

Game development is the engineering and production discipline behind a playable build: architecture, asset pipelines, version control, build automation and milestone planning. The work is to keep a complex real-time system buildable and the team aligned.

Knowledge-only: no software is required.

## When to Use
- Planning a game project: milestones, team roles and deliverables.
- Choosing a project structure, engine and asset pipeline.
- Setting up version control, branching and build automation for a game team.
- Turning a design into a technical plan and task breakdown.

Not for: writing gameplay code (use `gameplay-programming`), engine-specific workflows (use `unity-development` or `unreal-engine-development`), or QA (use `game-testing`).

## Procedure
1. Confirm the target platforms, engine, team size and timeline.
2. Define the vertical slice as the first milestone: what must be playable and why.
3. Choose the architecture: entity/component vs. object, scene structure, data vs. code.
4. Set up the asset pipeline: naming, import settings, LOD/texture budgets, source control rules.
5. Plan build automation: one-command builds per platform, CI checks, versioned builds.
6. Break the vertical slice into tasks with owners and dependencies.
7. Define the review cadence: playtest build, retrospective, next milestone.

## Pitfalls
- Choosing a milestone that is a demo reel instead of a playable slice.
- Binary assets in a repo without large-file storage or import settings.
- Per-machine build setups with no one-command build or CI check.
- Over-engineering the engine layer before the first playable.
- Planning content before the slice's tools and pipelines are proven.

## Verification
- The vertical slice has a definition of done and a playable build date.
- Architecture choices are written down with their trade-offs.
- Asset naming, budgets and version-control rules are documented.
- A clean checkout can build with one command on each target platform.
- Tasks have owners, dependencies and acceptance checks.
