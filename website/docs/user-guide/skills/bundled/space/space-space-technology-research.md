---
title: "Space Technology Research"
sidebar_label: "Space Technology Research"
description: "Space technology research — spacecraft subsystems, environment, materials, qualification and readiness"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Space Technology Research

Space technology research — spacecraft subsystems, environment, materials, qualification and readiness.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/space/space-technology-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `space-technology`, `spacecraft`, `subsystems`, `radiation`, `qualification` |
| Related skills | [`space-mission-research`](/docs/user-guide/skills/bundled/space/space-space-mission-research), [`orbital-mechanics`](/docs/user-guide/skills/bundled/space/space-orbital-mechanics), [`electronic-circuit-design`](/docs/user-guide/skills/bundled/engineering/engineering-electronic-circuit-design), [`hardware-testing`](/docs/user-guide/skills/bundled/engineering/engineering-hardware-testing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Space Technology Research

Space technology research covers the hardware and subsystems that fly — power, thermal, attitude control, propulsion, communications, avionics and structures — and the environment and qualification standards they must survive.

Knowledge-only: no software is required.

## When to Use
- Researching spacecraft subsystems and their trade-offs.
- Assessing the space environment: radiation, plasma, debris, atomic oxygen, thermal extremes.
- Planning qualification and testing: thermal-vacuum, vibration, radiation.
- Evaluating a technology's readiness level and flight heritage.
- Researching launch, in-space manufacturing or additive manufacturing.

Not for: mission-level planning (use `space-mission-research`), or circuit design (use `electronic-circuit-design`).

## Procedure
1. State the subsystem, mission class, orbit and lifetime.
2. Identify the dominant environment and its requirements: radiation dose, temperature range, vibration.
3. Review the candidate technology against performance, mass, power, cost and heritage.
4. Check the readiness level and the evidence behind it (flight, test or analysis).
5. Specify the qualification and acceptance test flow.
6. Identify the applicable standards and interfaces (ECSS, NASA, CubeSat, ITU).
7. Report the trade-offs, risks and what must be tested before flight.

## Pitfalls
- Assuming a readiness level from a laboratory demonstration.
- Ignoring radiation effects (total ionising dose, single-event effects) for long missions.
- Underestimating thermal or power margins.
- Treating commercial off-the-shelf hardware as qualified without evidence.
- Confusing a standard's edition with a generic requirement.

## Verification
- Orbit, lifetime and environment are stated.
- Every technology claim cites heritage or test evidence.
- Readiness level and qualification status are explicit.
- Applicable standards are named with their edition.
- The knowledge-only statement is included.
