---
name: space-mission-research
description: "Space mission research — concept studies, requirements, launch, operations, cost and risk."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [space-mission, systems-engineering, requirements, cost, risk]
    related_skills: [space-technology-research, orbital-mechanics, planetary-science, engineering-drawing]
    category: space
---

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
