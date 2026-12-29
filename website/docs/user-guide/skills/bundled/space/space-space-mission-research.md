---
title: "Space Mission Research — Space mission research — concept studies, requirements, launch, operations, cost and risk"
sidebar_label: "Space Mission Research"
description: "Space mission research — concept studies, requirements, launch, operations, cost and risk"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Space Mission Research

Space mission research — concept studies, requirements, launch, operations, cost and risk.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/space/space-mission-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `space-mission`, `systems-engineering`, `requirements`, `cost`, `risk` |
| Related skills | [`space-technology-research`](/docs/user-guide/skills/bundled/space/space-space-technology-research), [`orbital-mechanics`](/docs/user-guide/skills/bundled/space/space-orbital-mechanics), [`planetary-science`](/docs/user-guide/skills/bundled/space/space-planetary-science), [`engineering-drawing`](/docs/user-guide/skills/bundled/engineering/engineering-engineering-drawing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Space Mission Research

Space mission research turns a science goal into a feasible mission. This skill covers concept studies, requirements, launch and operations, cost and schedule, risk and planetary protection.

Knowledge-only: no software is required.

## When to Use
- Developing or appraising a mission concept (early formulation phase).
- Writing science requirements, a science traceability matrix or an instrument specification.
- Comparing launch vehicles, orbits, mission classes or international partners.
- Reviewing cost, schedule, risk, planetary protection or debris compliance.

Not for: trajectory computation (use `orbital-mechanics`), or subsystem technology (use `space-technology-research`).

## Procedure
1. State the science objective, the measurement and the required precision.
2. Build a science traceability matrix: objective → observable → instrument → requirement.
3. Define the mission architecture: orbit, launch vehicle, spacecraft bus, ground segment and operations concept.
4. Check feasibility against mass, power, data rate, thermal and propulsion budgets.
5. Estimate cost and schedule with a stated method (analogy, parametric or bottom-up) and its uncertainty.
6. Identify risks and mitigations; check planetary protection and debris-mitigation requirements.
7. Compare alternatives and state the trade-offs.

## Pitfalls
- Requirements that are not traceable to a science objective.
- Underestimating operations and ground-segment cost.
- Assuming launch-vehicle performance without a margin.
- Ignoring planetary protection for a body that could host life.
- Presenting a cost estimate without its basis and range.

## Verification
- The traceability matrix links every requirement to an objective.
- Mass, power, data and thermal budgets are checked with margins.
- Cost and schedule estimates state their method and uncertainty.
- Planetary protection and debris requirements are addressed.
- The knowledge-only statement is included.
