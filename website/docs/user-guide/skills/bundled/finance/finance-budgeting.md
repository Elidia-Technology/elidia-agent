---
title: "Budgeting"
sidebar_label: "Budgeting"
description: "Build and control budgets — operating plans, cash budgets, zero-based and rolling forecasts with variance review"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Budgeting

Build and control budgets — operating plans, cash budgets, zero-based and rolling forecasts with variance review.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/finance/budgeting` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `budgeting`, `planning`, `forecast`, `variance` |
| Related skills | [`management-accounting`](/docs/user-guide/skills/bundled/finance/finance-management-accounting), [`financial-forecasting`](/docs/user-guide/skills/optional/finance/finance-financial-forecasting), [`financial-planning`](/docs/user-guide/skills/optional/business/business-financial-planning), [`cost-accounting`](/docs/user-guide/skills/bundled/finance/finance-cost-accounting) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Budgeting

The boundary, first: this skill supports budget preparation and variance review — it does not approve spending, and every figure is tied to an assumption or a source the user supplies.

Knowledge-only: no software is required.

## When to Use
- Preparing an annual operating budget by department, cost centre or revenue line.
- Building a cash budget or rolling forecast.
- Applying zero-based budgeting to challenge baseline spend.
- Reviewing budget-versus-actual variances and reforecasting.

Not for: detailed cost allocation (use `cost-accounting`), multi-year financial models (use `financial-forecasting`), or KPI reporting (use `management-accounting`).

## Procedure
1. Confirm the budget period, currency, organisational structure and the planning assumptions.
2. Collect the drivers: volume, price, headcount, rates, utilisation and known commitments.
3. Build revenue from drivers first, then variable costs, then fixed costs and capital items.
4. Choose the method: incremental, zero-based or driver-based, and state why.
5. Prepare the cash budget from expected receipts and payments, including timing lags.
6. Add contingency only where justified and label it.
7. Agree the variance thresholds and reporting cadence for the control cycle.
8. Reforecast against actuals and explain each material variance by driver.

## Pitfalls
- Budgeting from last year's numbers without testing the drivers.
- Ignoring working-capital timing so profit looks fine but cash does not.
- Building a single-point budget with no downside scenario.
- Hiding contingency inside line items.
- Comparing actuals to a budget built on different assumptions without restating.

## Verification
- Every budget line ties to a driver or stated assumption.
- Revenue, cost and cash budgets are internally consistent.
- Method (incremental, zero-based, driver-based) is stated.
- Variance thresholds and review cadence are defined.
- Reforecast explains material variances by driver.
