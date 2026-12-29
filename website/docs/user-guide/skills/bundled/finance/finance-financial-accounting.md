---
title: "Financial Accounting"
sidebar_label: "Financial Accounting"
description: "Record and close the books — double entry, accruals, adjustments, trial balance and financial statements"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Financial Accounting

Record and close the books — double entry, accruals, adjustments, trial balance and financial statements.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/finance/financial-accounting` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `accounting`, `bookkeeping`, `double-entry`, `close` |
| Related skills | [`management-accounting`](/docs/user-guide/skills/bundled/finance/finance-management-accounting), [`financial-statement-analysis`](/docs/user-guide/skills/bundled/finance/finance-financial-statement-analysis), [`financial-auditing-support`](/docs/user-guide/skills/bundled/finance/finance-financial-auditing-support), [`tax-research`](/docs/user-guide/skills/bundled/finance/finance-tax-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Financial Accounting

The boundary, first: this skill supports accounting work and research — it is not a substitute for a licensed accountant or auditor, and filing obligations are confirmed against the named jurisdiction's current rules, never stated from memory.

Knowledge-only: no software is required.

## When to Use
- Recording transactions and preparing journal entries under double entry.
- Preparing month-end or year-end adjusting entries (accruals, prepayments, depreciation, provisions).
- Closing the period and producing a trial balance and financial statements.
- Mapping accounts to the chart of accounts and an accounting standard (US GAAP, IFRS or local GAAP).

Not for: internal decision reports (use `management-accounting`), ratio and trend analysis (use `financial-statement-analysis`), or audit fieldwork (use `financial-auditing-support`).

## Procedure
1. Confirm the reporting entity, period, functional currency and accounting framework before posting anything.
2. Read each source document and classify it: asset, liability, equity, income or expense.
3. Post the journal entry with both sides, the date, the narration and the source document reference.
4. Apply the matching principle: accrue expenses and revenue in the period they relate to, not when cash moves.
5. Record adjusting entries for depreciation, amortisation, accruals, prepayments, provisions and tax.
6. Produce the trial balance and confirm debits equal credits.
7. Prepare the income statement, balance sheet and cash flow statement from the adjusted trial balance.
8. List every judgement, estimate and unreconciled item in a close memo for review.

## Pitfalls
- Posting one-sided entries or adjusting figures to force a trial balance to agree.
- Mixing capital expenditure with operating expense.
- Applying a tax or standard rule without confirming the jurisdiction and framework.
- Omitting accruals so profit flatters the period.
- Losing the link between a journal entry and its source document.

## Verification
- Every entry balances and cites its source document.
- Adjusting entries cover accruals, prepayments, depreciation and provisions for the period.
- The trial balance agrees and the statements tie to it.
- Framework, currency and jurisdiction are recorded.
- Estimates and unverifiable items are labelled as such.
