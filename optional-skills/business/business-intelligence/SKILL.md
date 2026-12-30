---
name: business-intelligence
description: "Design BI reporting — metrics, data sources, dashboards and decision cadence with honest data caveats."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [business, bi, metrics, dashboards]
    related_skills: [financial-planning, market-research, business-strategy]
    category: business
    requires_toolsets: [terminal]
---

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
