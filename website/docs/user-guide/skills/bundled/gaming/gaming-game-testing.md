---
title: "Game Testing — Test games — functional, gameplay, balance, compatibility, performance and playtest evidence"
sidebar_label: "Game Testing"
description: "Test games — functional, gameplay, balance, compatibility, performance and playtest evidence"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Game Testing

Test games — functional, gameplay, balance, compatibility, performance and playtest evidence.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/gaming/game-testing` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `testing`, `qa`, `playtest`, `bug-report` |
| Related skills | [`game-optimization`](/docs/user-guide/skills/optional/gaming/gaming-game-optimization), [`gameplay-programming`](/docs/user-guide/skills/bundled/gaming/gaming-gameplay-programming), [`game-ai`](/docs/user-guide/skills/bundled/gaming/gaming-game-ai), [`quality-assurance`](/docs/user-guide/skills/bundled/software-development/software-development-quality-assurance) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Game Testing

Game testing verifies that the game plays as designed on every target platform and configuration, and finds the fun, balance and technical problems that players will hit. The work is to plan coverage, write reproducible bug reports and turn playtests into decisions.

Knowledge-only: no software is required.

## When to Use
- Planning QA coverage for a milestone, vertical slice or release.
- Writing bug reports and test cases for gameplay features.
- Designing a playtest session and collecting useful feedback.
- Checking compatibility across platforms, controllers and hardware tiers.

Not for: writing automated test code (use `quality-assurance`), fixing bugs (use `gameplay-programming`), or performance profiling (use `game-optimization`).

## Procedure
1. Build the test matrix: platforms, devices, controllers, resolutions, hardware tiers.
2. For each feature, write the happy path, failure path and boundary cases.
3. Test progression, save/load, settings and localization early.
4. Run structured playtests with fresh players and record observations, not opinions.
5. Report every bug with steps, expected vs. actual, build, platform and severity.
6. Check compatibility on minimum and recommended hardware.
7. Verify fixes against the original repro before closing.

## Pitfalls
- Testing only the happy path on the developer's machine.
- Playtest feedback recorded as vague impressions with no repro or timestamp.
- Compatibility checked late, after content is locked.
- Bug reports without build number, platform or exact steps.
- Closing a bug without re-running the original reproduction.

## Verification
- The test matrix covers platforms, input devices and hardware tiers.
- Features have happy-path, failure and boundary cases.
- Playtest notes are observations tied to time and build.
- Bug reports include steps, expected, actual, build and severity.
- Every fix is re-verified against its repro.
