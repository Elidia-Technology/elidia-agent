---
title: "Microservices Architecture"
sidebar_label: "Microservices Architecture"
description: "Design microservices — service boundaries, contracts, communication, data ownership and operations"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Microservices Architecture

Design microservices — service boundaries, contracts, communication, data ownership and operations.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/microservices-architecture` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `microservices`, `architecture`, `services`, `boundaries` |
| Related skills | [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture), [`distributed-systems-engineering`](/docs/user-guide/skills/bundled/software-development/software-development-distributed-systems-engineering), [`api-development`](/docs/user-guide/skills/bundled/software-development/software-development-api-development), [`backend-development`](/docs/user-guide/skills/bundled/software-development/software-development-backend-development), [`cloud-architecture`](/docs/user-guide/skills/optional/software-development/software-development-cloud-architecture) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Microservices Architecture

Microservices architecture splits an application into independently deployable services. The design question is where to draw boundaries and how services communicate and own their data without creating a distributed monolith. It is a trade-off, not a default.

Knowledge-only: no software is required.

## When to Use
- Deciding whether and how to split an application into services.
- Defining service boundaries and ownership.
- Choosing synchronous or asynchronous communication between services.
- Reviewing a service landscape for coupling and operational risk.
- Migrating from a monolith to services.

Not for: system-wide consistency and failure design (use `distributed-systems-engineering`), service internals (use `backend-development`), or connecting external systems (use `system-integration`).

## Procedure
1. Start from business capabilities and data ownership; a service should own its data and its rules.
2. Draw boundaries where change is independent and teams can own a service end to end.
3. Define each service's contract and version it; never share a database across services.
4. Choose communication: synchronous calls for request/response, events for state changes and decoupling.
5. Plan for failure: timeouts, retries, circuit breaking and fallbacks across service calls.
6. Decide the operational model: deployment, discovery, observability and who owns on-call.
7. Start with a modular monolith when the boundaries are not yet proven; extract services when the cost is justified.
8. Verify the design against real workflows and data flows.

## Pitfalls
- Splitting by technical layer instead of business capability.
- Shared databases that couple services at the schema level.
- Synchronous chains where one slow service stalls the whole request.
- Chatty service-to-service calls.
- Distributed transactions where a saga or eventual consistency would fit.
- Operational cost underestimated for small teams.
- Boundaries drawn before the domain is understood.

## Verification
- Each service owns its data and has a clear responsibility.
- Contracts are versioned and documented.
- Communication style is justified per interaction.
- Failure handling exists across service boundaries.
- Operational ownership and observability are defined.
- The design is compared against a modular monolith alternative.
