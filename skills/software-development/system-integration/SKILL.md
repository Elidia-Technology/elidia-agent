---
name: system-integration
description: "Integrate systems — interfaces, data mapping, authentication, error handling and cutover."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, integration, interfaces, data-mapping, cutover]
    related_skills: [api-development, backend-development, distributed-systems-engineering, data-protection-compliance, rest-graphql-debug]
    category: software-development
---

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
