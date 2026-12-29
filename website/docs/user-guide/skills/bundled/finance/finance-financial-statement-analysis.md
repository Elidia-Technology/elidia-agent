---
title: "Financial Statement Analysis"
sidebar_label: "Financial Statement Analysis"
description: "Analyse financial statements — ratios, common-size trends, DuPont, earnings quality and cash conversion"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Financial Statement Analysis

Analyse financial statements — ratios, common-size trends, DuPont, earnings quality and cash conversion.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/finance/financial-statement-analysis` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `analysis`, `ratios`, `statements`, `earnings-quality` |
| Related skills | [`financial-accounting`](/docs/user-guide/skills/bundled/finance/finance-financial-accounting), [`cash-flow-analysis`](/docs/user-guide/skills/bundled/finance/finance-cash-flow-analysis), [`corporate-finance`](/docs/user-guide/skills/bundled/finance/finance-corporate-finance), [`3-statement-model`](/docs/user-guide/skills/optional/finance/finance-3-statement-model) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Financial Statement Analysis

The boundary, first: this skill provides analysis and research support only — it is not investment advice, and every figure is quoted from a filing or document the user supplies or names.

Knowledge-only: no software is required.

## When to Use
- Analysing a company's income statement, balance sheet and cash flow statement.
- Computing and interpreting liquidity, leverage, efficiency and profitability ratios.
- Comparing a company with peers or across periods using common-size statements.
- Assessing earnings quality, accruals and cash conversion.

Not for: recording the books (use `financial-accounting`), cash forecasting and runway (use `cash-flow-analysis`), or valuation and capital decisions (use `corporate-finance`).

## Procedure
1. Confirm the company, reporting periods, currency and accounting framework (US GAAP or IFRS).
2. Restate figures to a common basis: same units, same period length, continuing operations where disclosed.
3. Build common-size statements (each line as a percentage of revenue or total assets) to compare periods and peers.
4. Compute ratios by category: liquidity, leverage, efficiency, profitability and market multiples, stating each formula.
5. Decompose return on equity with DuPont (margin, asset turnover, leverage).
6. Compare operating cash flow with net income and check accruals, working capital and one-off items.
7. Read the notes for accounting policy changes, contingencies, related parties and off-balance items.
8. State trends, peer differences, the evidence behind each, and what the data cannot show.

## Pitfalls
- Comparing ratios across companies with different accounting policies or fiscal calendars.
- Treating a single period's ratio as a trend.
- Ignoring one-off gains, restructuring charges or discontinued operations.
- Using average balances for ratios computed on period-end figures inconsistently.
- Taking numbers from a source without citing the filing and period.

## Verification
- Every figure is cited to a filing or document and period.
- Ratio formulas are stated and applied consistently.
- Common-size and peer comparisons use a common basis.
- Earnings-quality and note disclosures are checked.
- Analysis is labelled as analysis, not investment advice.
