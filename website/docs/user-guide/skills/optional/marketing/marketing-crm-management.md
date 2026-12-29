---
title: "Crm Management — Manage CRM data — pipeline hygiene, records, reporting and data quality"
sidebar_label: "Crm Management"
description: "Manage CRM data — pipeline hygiene, records, reporting and data quality"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Crm Management

Manage CRM data — pipeline hygiene, records, reporting and data quality.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/marketing/crm-management` |
| Path | `optional-skills/marketing/crm-management` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `marketing`, `crm`, `sales`, `data`, `pipeline` |
| Related skills | [`sales-prospecting`](/docs/user-guide/skills/bundled/marketing/marketing-sales-prospecting), [`lead-generation`](/docs/user-guide/skills/bundled/marketing/marketing-lead-generation), [`marketing-automation`](/docs/user-guide/skills/optional/marketing/marketing-marketing-automation), [`sales-funnel-optimization`](/docs/user-guide/skills/bundled/marketing/marketing-sales-funnel-optimization) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# CRM Management

CRM management keeps the record of customers and pipeline accurate enough to trust. This skill covers schema checks, data hygiene, stage definitions and reporting — working on a CRM the user provides.

A CRM system, its data export or its API must be provided or made accessible by the user; the agent cannot verify that a CRM is configured, connected or complete — confirm with the user before giving environment-specific steps. Never export or copy personal data to a tool the user has not approved.

## When to Use
- Cleaning and deduplicating CRM records.
- Standardising pipeline stages, fields and activity logging.
- Building pipeline reports from CRM exports.
- Auditing data quality before a migration or a reporting change.

Not for: building prospect lists (use `sales-prospecting`), designing lead capture (use `lead-generation`), or running automation workflows (use `marketing-automation`).

## Procedure
1. Confirm the CRM platform, the data export or API access, and the permitted use.
2. Inspect the schema: objects, fields, stage values and required properties.
3. Back up or snapshot the data before any bulk change.
4. Deduplicate records and standardise field formats (dates, names, company names).
5. Define pipeline stages and the entry/exit criteria for each.
6. Set activity-logging rules and ownership for records.
7. Build reports for pipeline, conversion and data quality; schedule review.

## Pitfalls
- Running bulk edits or deletions without a backup.
- Exporting personal data to unapproved tools or logs.
- Leaving stage definitions inconsistent between teams.
- Deleting records that carry contract or history obligations.
- Treating the CRM as a contact list with no ownership rules.

## Verification
- The CRM platform, access and permitted use are confirmed.
- A backup exists before any bulk change.
- Deduplication and field-standardisation results are reported.
- Stage definitions and ownership rules are documented.
