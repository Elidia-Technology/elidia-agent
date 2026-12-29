---
title: "Cash Flow Analysis"
sidebar_label: "Cash Flow Analysis"
description: "Analyse and project cash flow — operating, investing and financing flows, working capital, runway and cash conversion"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Cash Flow Analysis

Analyse and project cash flow — operating, investing and financing flows, working capital, runway and cash conversion.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/finance/cash-flow-analysis` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `cash-flow`, `liquidity`, `working-capital`, `runway` |
| Related skills | [`financial-statement-analysis`](/docs/user-guide/skills/bundled/finance/finance-financial-statement-analysis), [`financial-forecasting`](/docs/user-guide/skills/optional/finance/finance-financial-forecasting), [`corporate-finance`](/docs/user-guide/skills/bundled/finance/finance-corporate-finance), [`dcf-model`](/docs/user-guide/skills/optional/finance/finance-dcf-model) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Cash Flow Analysis

The boundary, first: this skill provides cash-flow analysis and forecasting support — it is not investment or financing advice, and every figure is tied to a statement, ledger or assumption the user supplies.

Knowledge-only: no software is required.

## When to Use
- Building or reading a cash flow statement (direct or indirect method).
- Assessing liquidity, free cash flow and cash conversion.
- Projecting cash inflows and outflows and runway.
- Analysing working-capital cycles and their cash impact.
- Explaining the gap between profit and operating cash flow.

Not for: statutory cash flow statement preparation (use `financial-accounting`), ratio analysis of statements (use `financial-statement-analysis`), or multi-year models (use `financial-forecasting`).

## Procedure
1. Confirm the period, currency and whether the view is historical or projected.
2. Split flows into operating, investing and financing activities.
3. Reconcile operating cash flow to net income through non-cash items and working-capital changes.
4. Compute free cash flow (operating cash flow minus capital expenditure) and the cash conversion ratio.
5. Analyse the cash conversion cycle: receivable days, inventory days and payable days.
6. Project cash by month from drivers and payment timing; model a base and a downside case.
7. Compute runway as cash divided by average net monthly burn, stating the burn definition.
8. Identify the largest sensitivities and the funding gap, if any.

## Pitfalls
- Confusing profit with cash, or EBITDA with cash flow.
- Ignoring payment timing and seasonality.
- Treating one-off asset sales or financing as operating cash.
- Computing runway from a burn that excludes capex or debt service.
- Using a single point forecast with no downside case.

## Verification
- Operating, investing and financing flows are separated and reconciled.
- Free cash flow and cash conversion are computed with stated formulas.
- Working-capital drivers and timing are included in projections.
- Runway and burn definitions are explicit.
- Base and downside cases are shown with their assumptions.
