---
title: "Marketing Analytics — Measure marketing performance — tracking, attribution, dashboards and honest reporting"
sidebar_label: "Marketing Analytics"
description: "Measure marketing performance — tracking, attribution, dashboards and honest reporting"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Marketing Analytics

Measure marketing performance — tracking, attribution, dashboards and honest reporting.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/marketing/marketing-analytics` |
| Path | `optional-skills/marketing/marketing-analytics` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `marketing`, `analytics`, `measurement`, `attribution`, `reporting` |
| Related skills | [`campaign-performance-analysis`](/docs/user-guide/skills/optional/marketing/marketing-campaign-performance-analysis), [`conversion-rate-optimization`](/docs/user-guide/skills/optional/marketing/marketing-conversion-rate-optimization), [`sales-funnel-optimization`](/docs/user-guide/skills/bundled/marketing/marketing-sales-funnel-optimization), [`business-intelligence`](/docs/user-guide/skills/optional/business/business-business-intelligence) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Marketing Analytics

Marketing analytics turns activity data into trustworthy measurement: consistent definitions, valid tracking and reporting that separates fact from attribution assumption.

Analytics platforms, tracking data or exports must be provided or made accessible by the user; the agent cannot verify that tracking is installed or that a dataset is complete — confirm with the user before giving environment-specific steps. Never expose personal data in dashboards or logs.

## When to Use
- Defining marketing metrics and how they are calculated.
- Reviewing a tracking plan or auditing data quality.
- Choosing an attribution model and explaining its limits.
- Building or reviewing a marketing dashboard.

Not for: a single campaign's results (use `campaign-performance-analysis`), conversion experiments (use `conversion-rate-optimization`), or the sales funnel view (use `sales-funnel-optimization`).

## Procedure
1. Confirm the data sources, access and the metrics that matter to the business goal.
2. Write metric definitions: numerator, denominator, window and filters.
3. Review the tracking plan: events, properties, conversions and consent.
4. Audit data quality: duplicates, missing events, bot traffic and gaps.
5. Choose an attribution model and state its limitations.
6. Build the dashboard around decisions, not vanity metrics.
7. Review insights with stakeholders and record what changed.

## Pitfalls
- Reporting metrics with no shared definition.
- Treating attribution as exact truth.
- Ignoring tracking gaps or consent impacts.
- Exposing personal data in dashboards.
- Changing a metric definition without versioning it.

## Verification
- Metric definitions are written and shared.
- Data quality issues are reported.
- The attribution model and its limits are stated.
- Dashboard metrics map to a decision.
