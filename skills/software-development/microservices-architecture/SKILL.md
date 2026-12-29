---
name: microservices-architecture
description: "Design microservices — service boundaries, contracts, communication, data ownership and operations."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, microservices, architecture, services, boundaries]
    related_skills: [software-architecture, distributed-systems-engineering, api-development, backend-development, cloud-architecture]
    category: software-development
---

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
