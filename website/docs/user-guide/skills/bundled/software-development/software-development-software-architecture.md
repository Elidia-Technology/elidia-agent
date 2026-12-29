---
title: "Software Architecture — Design software architecture — boundaries, components, quality attributes and trade-offs"
sidebar_label: "Software Architecture"
description: "Design software architecture — boundaries, components, quality attributes and trade-offs"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Software Architecture

Design software architecture — boundaries, components, quality attributes and trade-offs.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/software-architecture` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `architecture`, `design`, `boundaries`, `trade-offs` |
| Related skills | [`backend-development`](/docs/user-guide/skills/bundled/software-development/software-development-backend-development), [`frontend-development`](/docs/user-guide/skills/bundled/software-development/software-development-frontend-development), [`microservices-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-microservices-architecture), [`distributed-systems-engineering`](/docs/user-guide/skills/bundled/software-development/software-development-distributed-systems-engineering), [`system-integration`](/docs/user-guide/skills/bundled/software-development/software-development-system-integration) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Software Architecture

Software architecture is the set of decisions that are hard to change later: how a system is divided into components, how they communicate, what data each owns, and which quality attributes the design prioritises. A good architecture makes the important trade-offs explicit and leaves room for the system to change.

Knowledge-only: no software is required.

## When to Use
- Designing a new system or a major feature that crosses component boundaries.
- Reviewing an existing architecture for risks, coupling or scaling limits.
- Deciding between a monolith, modular monolith, services or event-driven design.
- Documenting architectural decisions and their consequences.

Not for: detailed backend or frontend implementation (use `backend-development` / `frontend-development`), splitting into services (use `microservices-architecture`), or network-level failure design (use `distributed-systems-engineering`).

## Procedure
1. State the functional requirements, the non-functional requirements (quality attributes), and the constraints (team size, budget, deadline, compliance).
2. Rank the quality attributes — scalability, availability, security, maintainability, latency, cost — because they conflict.
3. Identify the main components and assign each one clear responsibility and ownership of its data.
4. Define the interfaces between components: protocols, data contracts, and what crosses each boundary.
5. Choose an architecture style that fits the ranked attributes and the team's capacity, and record why the alternatives were rejected.
6. Trace the critical paths end to end to find bottlenecks, single points of failure and coupling.
7. Write an architecture decision record for each significant choice: context, options, decision, consequences.
8. Re-check the design against the original requirements before implementation starts.

## Pitfalls
- Picking a fashionable style before understanding the requirements and team capacity.
- Optimising for scale that the workload does not require.
- Leaving component boundaries vague so everything couples to everything.
- Designing for hypothetical requirements instead of stated ones.
- Recording decisions without alternatives or consequences, so the reasoning is lost.
- Treating an architecture diagram as the design when the contracts and data ownership are what matter.

## Verification
- Every ranked quality attribute has a design decision that addresses it.
- Each component has a single responsibility and clear data ownership.
- Interfaces and data contracts are written down.
- Critical paths have been traced and known failure points noted.
- Significant decisions have an architecture decision record.
- The design is checked against the original requirements.
