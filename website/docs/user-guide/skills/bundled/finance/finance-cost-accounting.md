---
title: "Cost Accounting"
sidebar_label: "Cost Accounting"
description: "Determine product and service costs — job, process and activity-based costing, overhead allocation, standard cost variance"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Cost Accounting

Determine product and service costs — job, process and activity-based costing, overhead allocation, standard cost variance.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/finance/cost-accounting` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `accounting`, `costing`, `overhead`, `standard-cost` |
| Related skills | [`management-accounting`](/docs/user-guide/skills/bundled/finance/finance-management-accounting), [`budgeting`](/docs/user-guide/skills/bundled/finance/finance-budgeting), [`financial-accounting`](/docs/user-guide/skills/bundled/finance/finance-financial-accounting) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Cost Accounting

The boundary, first: this skill supports cost measurement and analysis — cost figures come from the entity's records or the user's data, and allocation bases are stated explicitly.

Knowledge-only: no software is required.

## When to Use
- Costing a product, job, batch, service or project.
- Choosing a costing method: job order, process or activity-based costing.
- Allocating overhead to cost objects on a defensible basis.
- Setting standard costs and analysing price, quantity, mix and yield variances.
- Supporting inventory valuation and gross-margin analysis.

Not for: internal performance reporting (use `management-accounting`), budget preparation (use `budgeting`), or statutory bookkeeping (use `financial-accounting`).

## Procedure
1. Confirm the cost object, period, currency and the costing method that fits the production process.
2. Classify costs: direct material, direct labour, variable overhead and fixed overhead.
3. Trace direct costs to the cost object from source records.
4. Choose an allocation base for overhead (machine hours, labour hours, units, activity drivers) and justify it.
5. Compute the overhead rate and apply it; reconcile applied overhead to actual overhead.
6. For standard costing, set standards and split variances into price/rate and quantity/efficiency.
7. Handle work-in-progress and finished goods valuation and the treatment of under- or over-applied overhead.
8. Report unit cost, margin and the sensitivity to the allocation basis.

## Pitfalls
- Using a single overhead pool where activities differ widely.
- Treating fixed overhead per unit as a decision-relevant cost at different volumes.
- Allocating joint costs to products without stating the method and its limits.
- Ignoring normal loss, scrap and rework.
- Comparing unit costs built on different allocation bases.

## Verification
- Cost object, period, currency and method are recorded.
- Direct costs are traced to source records.
- Allocation bases and overhead rates are stated and justified.
- Applied overhead is reconciled to actual overhead.
- Variances are decomposed and under/over-applied balances explained.
