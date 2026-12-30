---
title: "Orbital Mechanics — Spacecraft orbital mechanics — transfers, delta-v budgets, launch windows and station-keeping"
sidebar_label: "Orbital Mechanics"
description: "Spacecraft orbital mechanics — transfers, delta-v budgets, launch windows and station-keeping"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Orbital Mechanics

Spacecraft orbital mechanics — transfers, delta-v budgets, launch windows and station-keeping.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/space/orbital-mechanics` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `orbital-mechanics`, `spacecraft`, `delta-v`, `transfers`, `astrodynamics` |
| Related skills | [`celestial-mechanics`](/docs/user-guide/skills/bundled/space/space-celestial-mechanics), [`space-mission-research`](/docs/user-guide/skills/bundled/space/space-space-mission-research), [`space-technology-research`](/docs/user-guide/skills/bundled/space/space-space-technology-research), [`planetary-science`](/docs/user-guide/skills/bundled/space/space-planetary-science) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Orbital Mechanics

Orbital mechanics designs and analyses spacecraft trajectories. This skill covers Keplerian motion, impulsive and low-thrust transfers, delta-v budgets, launch windows, gravity assists, orbit determination and constellation design.

Knowledge-only: no software is required.

## When to Use
- Sizing a transfer between two orbits (Hohmann, bi-elliptic, plane change).
- Building a delta-v budget and checking it against the rocket equation.
- Finding launch windows and phasing for an interplanetary or rendezvous mission.
- Designing station-keeping, deorbit or constellation geometry.

Not for: natural-body ephemerides and coordinate frames (use `celestial-mechanics`), or mission-level planning (use `space-mission-research`).

## Procedure
1. Define the initial and target orbits, central body, epoch and allowed time.
2. Compute the velocity changes with vis-viva, Hohmann or Lambert solutions; state impulsive versus finite-burn assumptions.
3. Sum the delta-v budget and convert to propellant mass with the Tsiolkovsky rocket equation and specific impulse.
4. Check timing: transfer duration, phasing, launch window and time-of-flight constraints.
5. Add operational items: station-keeping, plane maintenance, disposal and margins.
6. For low-thrust or gravity-assist trajectories, use patched conics or a numerical solver and state the method.
7. Report the design with its assumptions and a sensitivity to the key parameters.

## Pitfalls
- Forgetting plane-change costs, which can exceed the transfer cost.
- Mixing specific impulse units (seconds versus metres per second) in the rocket equation.
- Using impulsive results for low-thrust engines without correction.
- Omitting margins for navigation dispersions and station-keeping.
- Ignoring launch-site latitude when quoting achievable inclination.

## Verification
- Initial and target orbits, epoch and central body are stated.
- Every delta-v term is listed with its method.
- Propellant mass follows from the rocket equation with stated Isp.
- Timing, windows and margins are checked.
- The knowledge-only statement is included.
