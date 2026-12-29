---
title: "Contract Drafting Assistance"
sidebar_label: "Contract Drafting Assistance"
description: "Draft and redline contract clauses — structure, risk allocation and plain language — as drafting assistance"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Contract Drafting Assistance

Draft and redline contract clauses — structure, risk allocation and plain language — as drafting assistance.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/legal/contract-drafting-assistance` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `legal`, `contracts`, `drafting`, `redlining` |
| Related skills | [`aiutils-legal-analysis`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-legal-analysis), [`legal-risk-assessment`](/docs/user-guide/skills/bundled/legal/legal-legal-risk-assessment), [`corporate-law-research`](/docs/user-guide/skills/bundled/legal/legal-corporate-law-research), [`policy-analysis`](/docs/user-guide/skills/bundled/legal/legal-policy-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Contract Drafting Assistance

The boundary, first: this skill provides legal research and drafting assistance only — not legal advice, and not a substitute for a qualified lawyer. Contracts are jurisdiction-specific: confirm the governing law and jurisdiction, verify enforceability points against the current authoritative source, and never fabricate case law, statutes, regulations or citations — say when a point cannot be verified.

Knowledge-only: no software is required.

## When to Use
- Drafting or revising a clause, schedule or full agreement from an instruction.
- Redlining a counterparty draft and explaining proposed changes.
- Turning a commercial term sheet into contract language.

Not for: reviewing an existing contract for risks (use `aiutils-legal-analysis`) or legal risk scoring (use `legal-risk-assessment`).

## Procedure
1. Confirm parties, jurisdiction, governing law, deal type, commercial terms and which side you are drafting for.
2. Outline the agreement structure and check the term sheet against it.
3. Draft operative clauses in plain, consistent language with defined terms used exactly.
4. Allocate risk explicitly: obligations, conditions, liability, indemnities, termination, dispute resolution and governing law.
5. Compare against the counterparty draft where supplied and explain each proposed change.
6. Flag clauses needing local-law review, regulatory approval or a qualified lawyer's sign-off.

## Pitfalls
- Copying boilerplate from another jurisdiction without checking enforceability.
- Ambiguous or circular definitions and inconsistent terminology.
- Omitting termination, liability or dispute-resolution clauses.
- Presenting a draft as legal advice or as guaranteed enforceable.

## Verification
- Every commercial term from the instruction is reflected in the draft.
- Defined terms are used consistently and risk allocation is explicit.
- Jurisdiction-specific issues are flagged for counsel.
- The boundary statement is included.
