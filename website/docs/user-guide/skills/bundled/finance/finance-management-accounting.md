---
title: "Management Accounting"
sidebar_label: "Management Accounting"
description: "Prepare internal management reports — margins, variances, KPIs, segment performance and decision support"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Management Accounting

Prepare internal management reports — margins, variances, KPIs, segment performance and decision support.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/finance/management-accounting` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `accounting`, `management`, `reporting`, `variance` |
| Related skills | [`cost-accounting`](/docs/user-guide/skills/bundled/finance/finance-cost-accounting), [`budgeting`](/docs/user-guide/skills/bundled/finance/finance-budgeting), [`financial-accounting`](/docs/user-guide/skills/bundled/finance/finance-financial-accounting), [`financial-statement-analysis`](/docs/user-guide/skills/bundled/finance/finance-financial-statement-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Management Accounting

The boundary, first: this skill supports internal reporting and decision analysis — figures come from the entity's own records or the user's data, and every assumption is labelled.

Knowledge-only: no software is required.

## When to Use
- Producing monthly management accounts, margin or segment performance reports.
- Explaining budget-versus-actual or forecast-versus-actual variances.
- Building KPI packs and unit economics for an internal audience.
- Supporting make-or-buy, pricing, product or cost decisions with relevant-cost analysis.

Not for: statutory bookkeeping and close (use `financial-accounting`), detailed product costing (use `cost-accounting`), or external statement analysis (use `financial-statement-analysis`).

## Procedure
1. Confirm the audience, period, reporting currency and which decisions the report must support.
2. Pull the source figures from the ledger or the user's data; reconcile totals to the financial accounts.
3. Define the KPIs with their formula, unit and data source before computing.
4. Compute margin, contribution, fixed and variable costs and unit economics per segment or product.
5. Compare actual to budget or forecast and split each variance into price, volume, mix and rate effects.
6. Separate controllable from uncontrollable items and use only relevant costs for the decision.
7. State assumptions, estimates and any figure that could not be reconciled.
8. Close with the decision the numbers support and the sensitivity to the main assumption.

## Pitfalls
- Including sunk or allocated costs in a relevant-cost decision.
- Changing a KPI definition between periods without restating prior figures.
- Reporting a variance without explaining its drivers.
- Presenting management figures that do not tie back to the ledger.
- Mixing actuals, budget and forecast without labelling each.

## Verification
- Figures reconcile to the ledger or the stated data source.
- Every KPI has a written formula, unit and source.
- Variances are decomposed into their drivers.
- Assumptions and estimates are labelled.
- The report states the decision it supports.
