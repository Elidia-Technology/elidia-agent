---
title: "Financial Forecasting"
sidebar_label: "Financial Forecasting"
description: "Build financial forecasts and models — revenue drivers, three-statement projections, scenarios and sensitivity analysis"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Financial Forecasting

Build financial forecasts and models — revenue drivers, three-statement projections, scenarios and sensitivity analysis.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/finance/financial-forecasting` |
| Path | `optional-skills/finance/financial-forecasting` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `forecasting`, `modelling`, `scenarios`, `sensitivity` |
| Related skills | [`dcf-model`](/docs/user-guide/skills/optional/finance/finance-dcf-model), [`3-statement-model`](/docs/user-guide/skills/optional/finance/finance-3-statement-model), [`budgeting`](/docs/user-guide/skills/bundled/finance/finance-budgeting), [`financial-planning`](/docs/user-guide/skills/optional/business/business-financial-planning) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Financial Forecasting

Financial forecasting projects a business's revenue, costs, statements and cash from explicit drivers. The work is to build a model that ties together, documents its assumptions, and shows how the answer moves when a driver changes.

The terminal toolset runs the user's scripts and spreadsheet tooling (Python, spreadsheet libraries or a CLI). The model's assumptions, source data and environment must be supplied by the user; the agent cannot verify that a spreadsheet application or data pipeline is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Building a revenue or P&L forecast from volume, price and conversion drivers.
- Projecting a three-statement model and checking that it balances.
- Running base, upside and downside scenarios and sensitivity tables.
- Refreshing a forecast with actuals and explaining the variance.

Not for: strategic planning documents (use `financial-planning`), DCF valuation output (use `dcf-model`), or budget control cycles (use `budgeting`).

## Procedure
1. Confirm the forecast horizon, period granularity, currency and the decisions it must support.
2. Collect historicals and reconcile them to the accounts before using them as a base.
3. Define revenue drivers (units, price, churn, pipeline) and cost drivers (headcount, rates, utilisation) explicitly.
4. Project the income statement, balance sheet and cash flow from those drivers and link them so the balance sheet balances.
5. Separate assumptions from formulas and keep every input on an input sheet or labelled block.
6. Build scenario cases by varying the named drivers, not by overwriting outputs.
7. Run sensitivity analysis on the two or three drivers that move the result most.
8. Validate the model: balance check, sign and unit checks, and comparison of forecast year one to actuals.

## Pitfalls
- Hard-coding numbers inside formulas so assumptions cannot be audited.
- A model whose balance sheet does not balance, or where cash and debt do not tie.
- Mixing real and nominal figures or inconsistent units and currencies.
- Building one scenario and presenting it as the forecast.
- Never validating forecast year one against actuals.

## Verification
- Drivers, inputs and sources are documented and separated from formulas.
- The three statements link and the balance sheet balances.
- Scenarios vary named drivers and are labelled.
- Sensitivity analysis covers the most material drivers.
- The model's first forecast year is compared with actuals where available.
