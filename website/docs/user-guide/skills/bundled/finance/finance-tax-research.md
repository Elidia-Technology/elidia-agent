---
title: "Tax Research"
sidebar_label: "Tax Research"
description: "Research tax rules from primary sources — jurisdiction, rates, filings, deductions, cross-border and treaty points"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Tax Research

Research tax rules from primary sources — jurisdiction, rates, filings, deductions, cross-border and treaty points.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/finance/tax-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `finance`, `tax`, `research`, `compliance`, `jurisdiction` |
| Related skills | [`tax-law-research`](/docs/user-guide/skills/bundled/legal/legal-tax-law-research), [`gst-compliance-research`](/docs/user-guide/skills/bundled/finance/finance-gst-compliance-research), [`financial-accounting`](/docs/user-guide/skills/bundled/finance/finance-financial-accounting), [`legal-research`](/docs/user-guide/skills/bundled/legal/legal-legal-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Tax Research

The boundary, first: this skill provides tax research and decision support only — it is not tax advice, does not prepare or file returns, and every rule is cited to the primary authority in the named jurisdiction and tax year. Confirm with a qualified tax professional before acting.

Knowledge-only: no software is required.

## When to Use
- Researching how a jurisdiction taxes a transaction, income stream or entity type.
- Identifying the primary legislation, regulations and guidance that govern a tax question.
- Summarising filing obligations, rates, thresholds and deadlines for a named tax year.
- Researching cross-border tax, residency, withholding and tax-treaty positions.

Not for: GST/VAT mechanics and input credit (use `gst-compliance-research`), legal analysis of tax statutes (use `tax-law-research`), or preparing returns.

## Procedure
1. State the jurisdiction, taxpayer type, tax year and the facts the question depends on.
2. Identify the applicable tax type: income, corporate, withholding, consumption, property or payroll.
3. Locate the primary sources: statute, regulations, tax authority guidance, rulings and treaties.
4. Quote the relevant provision and check it is current for the named tax year.
5. Apply the provision to the facts step by step, stating each assumption.
6. Note differing authority, recent amendments and open interpretations.
7. Summarise the conclusion, the sources with dates, and what needs professional confirmation.
8. Flag cross-border items for treaty and permanent-establishment review.

## Pitfalls
- Citing a rate or threshold from memory instead of the current primary source.
- Applying a rule from the wrong jurisdiction or tax year.
- Treating secondary commentary as authority.
- Ignoring residency, permanent establishment or withholding rules in cross-border facts.
- Presenting research as definitive tax advice.

## Verification
- Jurisdiction, taxpayer type and tax year are stated.
- Each rule is cited to a primary source with its date.
- The application to the facts is step by step with assumptions.
- Conflicting authority and uncertainties are noted.
- The professional-confirmation boundary is included.
