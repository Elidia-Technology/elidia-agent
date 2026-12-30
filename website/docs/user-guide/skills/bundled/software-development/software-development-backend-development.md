---
title: "Backend Development — Build backend services — request handling, business logic, persistence and service reliability"
sidebar_label: "Backend Development"
description: "Build backend services — request handling, business logic, persistence and service reliability"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Backend Development

Build backend services — request handling, business logic, persistence and service reliability.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/backend-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `backend`, `services`, `persistence`, `reliability` |
| Related skills | [`api-development`](/docs/user-guide/skills/bundled/software-development/software-development-api-development), [`database-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-database-architecture), [`full-stack-development`](/docs/user-guide/skills/bundled/software-development/software-development-full-stack-development), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture), [`systematic-debugging`](/docs/user-guide/skills/bundled/software-development/software-development-systematic-debugging) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Backend Development

Backend development implements the server side of an application: receiving requests, enforcing business rules, reading and writing persistent data, and returning correct responses reliably. The backend is the authority for validation, authorisation and state, regardless of what any client assumes.

Knowledge-only: no software is required.

## When to Use
- Building or changing server-side logic, endpoints, workers or scheduled jobs.
- Reviewing a backend change for correctness, security or reliability.
- Designing how a service validates input and enforces rules.
- Diagnosing a backend error, slow request or data problem.

Not for: designing the API contract (use `api-development`), schema design (use `database-architecture`), or full-stack wiring (use `full-stack-development`).

## Procedure
1. Clarify the request, the expected response, the error cases and the side effects of the operation.
2. Validate and parse input at the boundary; reject malformed or unauthorised requests before any work.
3. Keep transport handling thin — parse, authenticate, call the service, format the response.
4. Put business rules in a service layer independent of the web framework so they can be tested directly.
5. Persist changes in transactions; make multi-step writes atomic and roll back on failure.
6. Handle failures explicitly: distinguish validation, not-found, conflict, authorisation and dependency errors, and log them with context.
7. Enforce timeouts on external calls, avoid N+1 queries, and return paginated results for lists.
8. Write tests for the happy path, boundary inputs, failure paths and authorisation.

## Pitfalls
- Business logic spread across controllers, models and database triggers.
- Trusting client-side validation as the only validation.
- Catching errors and returning success.
- Doing work inside a transaction that can block or fail slowly.
- Logging secrets or full sensitive payloads.
- Assuming a dependency will always respond; no timeouts or retries.
- Treating authorisation as authentication only.

## Verification
- Input is validated at every entry point.
- Authorisation is enforced server-side for every protected operation.
- Business rules are covered by tests independent of the framework.
- Multi-step writes roll back on failure.
- External calls have timeouts and bounded retries.
- Logs carry enough context to trace a request without exposing secrets.
