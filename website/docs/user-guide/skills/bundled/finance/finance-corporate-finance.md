---
title: "Corporate Finance"
sidebar_label: "Corporate Finance"
description: "Corporate finance decisions — capital structure, WACC, investment appraisal, valuation, payout and M&A analysis"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Corporate Finance

Corporate finance decisions — capital structure, WACC, investment appraisal, valuation, payout and M&A analysis.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/finance/corporate-finance` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `corporate-finance`, `valuation`, `wacc`, `capital-structure` |
| Related skills | [`dcf-model`](/docs/user-guide/skills/optional/finance/finance-dcf-model), [`comps-analysis`](/docs/user-guide/skills/optional/finance/finance-comps-analysis), [`cash-flow-analysis`](/docs/user-guide/skills/bundled/finance/finance-cash-flow-analysis), [`financial-statement-analysis`](/docs/user-guide/skills/bundled/finance/finance-financial-statement-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Corporate Finance

The boundary, first: this skill provides corporate-finance analysis and decision support only — it is not investment, legal or tax advice, and every input is sourced from the user's documents or a named public filing.

Knowledge-only: no software is required.

## When to Use
- Assessing capital structure, debt capacity and cost of capital (WACC).
- Appraising investment projects with NPV, IRR, payback and profitability index.
- Valuing a business or asset with DCF, comparable multiples or precedent transactions.
- Analysing dividend, buyback and reinvestment policy.
- Framing M&A, divestiture or financing options.

Not for: building the spreadsheet model (use `dcf-model`, `comps-analysis` or `3-statement-model`), cash forecasting (use `cash-flow-analysis`), or statement analysis (use `financial-statement-analysis`).

## Procedure
1. Confirm the company, currency, date and the decision to be supported.
2. Gather inputs: cash flows, cost of debt, tax rate, beta, risk-free rate, equity risk premium and terminal assumptions.
3. Compute WACC from market values of debt and equity, stating each input's source.
4. Appraise projects with incremental after-tax cash flows, discount at the appropriate rate and show NPV, IRR and payback.
5. Value with at least two methods (DCF and multiples) and reconcile the difference.
6. Run sensitivity and scenario analysis on the key value drivers.
7. Assess financing options against leverage, covenants, dilution and maturity profile.
8. State the recommendation, its assumptions and the evidence that would change it.

## Pitfalls
- Using book values instead of market values for capital structure weights.
- Mixing nominal cash flows with real discount rates, or pre-tax with post-tax figures.
- Ignoring terminal-value assumptions, which often dominate DCF value.
- Comparing multiples across companies with different growth, margin or accounting.
- Presenting a single valuation point without a range or sensitivity.

## Verification
- Currency, date, inputs and their sources are stated.
- WACC inputs and weights are shown and sourced.
- Appraisal uses incremental after-tax cash flows at the matching discount rate.
- At least two valuation methods are compared and reconciled.
- Sensitivities and scenarios accompany the recommendation.
