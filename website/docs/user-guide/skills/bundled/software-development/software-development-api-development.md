---
title: "Api Development — Design and build APIs — contracts, versioning, errors, authentication and documentation"
sidebar_label: "Api Development"
description: "Design and build APIs — contracts, versioning, errors, authentication and documentation"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Api Development

Design and build APIs — contracts, versioning, errors, authentication and documentation.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/api-development` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `api`, `rest`, `graphql`, `contracts` |
| Related skills | [`backend-development`](/docs/user-guide/skills/bundled/software-development/software-development-backend-development), [`system-integration`](/docs/user-guide/skills/bundled/software-development/software-development-system-integration), [`full-stack-development`](/docs/user-guide/skills/bundled/software-development/software-development-full-stack-development), [`application-security`](/docs/user-guide/skills/optional/software-development/software-development-application-security), [`rest-graphql-debug`](/docs/user-guide/skills/optional/software-development/software-development-rest-graphql-debug) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# API Development

API development designs and builds the interface programs use to talk to each other: the contract, the semantics, the error model, authentication and how the API evolves without breaking clients. The contract is the product; the implementation must match it.

Knowledge-only: no software is required.

## When to Use
- Designing a new API or changing an existing endpoint.
- Adding authentication, rate limits or pagination.
- Reviewing an API for consistency or breaking changes.
- Documenting an API for its consumers.

Not for: implementing the backend logic behind the API (use `backend-development`), debugging a specific call (use `rest-graphql-debug`), or integrating third-party systems (use `system-integration`).

## Procedure
1. Identify the consumers and the jobs they need to do; design resources and operations around them.
2. Choose a style — REST, GraphQL, RPC or streaming — from the data shape, caching and client needs.
3. Write the contract: paths, methods, request and response schemas, status codes and error format.
4. Define consistent naming, pagination, filtering and sorting.
5. Specify authentication and authorisation per endpoint and per resource.
6. Set rate limits, timeouts and retry semantics; document idempotency for unsafe operations.
7. Version the API and define a deprecation policy; list breaking changes explicitly.
8. Document with examples and keep the docs generated from or checked against the contract.

## Pitfalls
- Returning 200 with an error in the body.
- Inconsistent error shapes across endpoints.
- Unbounded list responses without pagination.
- Breaking changes shipped without versioning.
- Authentication without authorisation to the specific resource.
- Documentation that drifts from the implementation.
- Leaking internal identifiers or stack traces in errors.

## Verification
- Contract and implementation match, including status codes and schemas.
- Errors use one consistent format.
- List endpoints paginate with a maximum page size.
- Authentication and per-resource authorisation are tested.
- Versioning and deprecation policy are stated.
- Docs include working examples and are current.
