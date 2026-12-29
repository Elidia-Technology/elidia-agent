---
title: "Business Intelligence"
sidebar_label: "Business Intelligence"
description: "Design BI reporting — metrics, data sources, dashboards and decision cadence with honest data caveats"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Business Intelligence

Design BI reporting — metrics, data sources, dashboards and decision cadence with honest data caveats.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/business/business-intelligence` |
| Path | `optional-skills/business/business-intelligence` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `business`, `bi`, `metrics`, `dashboards` |
| Related skills | [`financial-planning`](/docs/user-guide/skills/optional/business/business-financial-planning), [`market-research`](/docs/user-guide/skills/bundled/business/business-market-research), [`business-strategy`](/docs/user-guide/skills/bundled/business/business-business-strategy) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Business Intelligence

A BI or spreadsheet platform (Power BI, Tableau, Looker, Metabase, Excel or similar) must be installed or accessible by the user for building reports; the agent cannot verify that a tool is installed, connected or licensed — confirm with the user before giving application-specific steps. The skill works from schemas, extracts or descriptions the user supplies.

## When to Use
- Designing reporting or dashboards around a decision.
- Defining metrics and reconciling them to source data.
- Reviewing existing dashboards for accuracy and usefulness.

Not for: financial forecasting (use `financial-planning`) or market analysis (use `market-research`).

## Procedure
1. Confirm the decisions the reporting must support, the audience and the refresh cadence.
2. Define each metric with formula, grain, source and owner.
3. Map data sources and quality issues — completeness, duplicates, time zones, late data.
4. Design the layout: headline KPIs, trends, drill-downs and exception views.
5. Validate numbers against a trusted source.
6. Document definitions, limitations and known gaps.

## Pitfalls
- The same metric defined differently in two reports.
- Dashboards with no decision attached.
- Publishing unvalidated numbers.
- Tracking vanity metrics that do not drive action.

## Verification
- Every metric has a formula, source and owner.
- Totals reconcile to a trusted source.
- Known data limitations are documented.
- The reporting cadence and audience are confirmed.
