---
title: "System Integration — Integrate systems — interfaces, data mapping, authentication, error handling and cutover"
sidebar_label: "System Integration"
description: "Integrate systems — interfaces, data mapping, authentication, error handling and cutover"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# System Integration

Integrate systems — interfaces, data mapping, authentication, error handling and cutover.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/system-integration` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `integration`, `interfaces`, `data-mapping`, `cutover` |
| Related skills | [`api-development`](/docs/user-guide/skills/bundled/software-development/software-development-api-development), [`backend-development`](/docs/user-guide/skills/bundled/software-development/software-development-backend-development), [`distributed-systems-engineering`](/docs/user-guide/skills/bundled/software-development/software-development-distributed-systems-engineering), [`data-protection-compliance`](/docs/user-guide/skills/bundled/legal/legal-data-protection-compliance), [`rest-graphql-debug`](/docs/user-guide/skills/optional/software-development/software-development-rest-graphql-debug) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# System Integration

System integration connects separate systems so they exchange data and actions reliably: interface mapping, authentication, error handling, reconciliation and a safe cutover. The hard part is usually the mismatch between systems, not the connection itself.

Knowledge-only: no software is required.

## When to Use
- Connecting an application to a third-party API, legacy system or internal service.
- Mapping data between systems with different models.
- Planning a migration or cutover between systems.
- Reviewing an integration for reliability and data integrity.

Not for: designing the API you expose (use `api-development`), debugging a live request (use `rest-graphql-debug`), or cloud infrastructure setup (use `cloud-architecture`).

## Procedure
1. Document both sides: endpoints or events, schemas, limits, authentication and rate limits.
2. Map fields and semantics explicitly, including units, time zones, identifiers and nullability.
3. Choose the integration pattern: synchronous call, webhook, batch or event stream.
4. Implement authentication and secret storage through configuration, never in code.
5. Handle failures: timeouts, retries with idempotency, dead-letter handling and alerting.
6. Reconcile data between systems and define the source of truth for each field.
7. Plan the cutover: dual-run, backfill, validation and rollback.
8. Test with real or representative data, including error responses.

## Pitfalls
- Assuming field names and formats match without checking.
- Retrying without idempotency and creating duplicates.
- Storing credentials in source or logs.
- Ignoring rate limits and quotas.
- No reconciliation so drift goes unnoticed.
- Cutover without rollback or validation.
- Testing only the happy path response.

## Verification
- Both interfaces and data mappings are documented.
- Authentication uses configured secrets.
- Failure paths have retries, idempotency and alerts.
- Reconciliation confirms data matches.
- Cutover has validation and rollback steps.
- The integration is tested against real or representative data.
