---
title: "Legal Risk Assessment — Assess legal and regulatory risk — likelihood, exposure, mitigations and escalation to counsel"
sidebar_label: "Legal Risk Assessment"
description: "Assess legal and regulatory risk — likelihood, exposure, mitigations and escalation to counsel"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Legal Risk Assessment

Assess legal and regulatory risk — likelihood, exposure, mitigations and escalation to counsel.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/legal/legal-risk-assessment` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `legal`, `risk`, `assessment`, `escalation` |
| Related skills | [`risk-management`](/docs/user-guide/skills/bundled/business/business-risk-management), [`compliance-auditing`](/docs/user-guide/skills/bundled/legal/legal-compliance-auditing), [`legal-research`](/docs/user-guide/skills/bundled/legal/legal-legal-research), [`aiutils-legal-analysis`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-legal-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Legal Risk Assessment

The boundary, first: this skill provides legal research and drafting assistance only — not legal advice, and not a substitute for a qualified lawyer. Legal risk is jurisdiction-specific: confirm the jurisdictions involved, verify every source of duty against the current authoritative source, and never fabricate case law, statutes, regulations or citations — say when a duty cannot be verified.

Knowledge-only: no software is required.

## When to Use
- Scoring legal or regulatory exposure for a decision, product or transaction.
- Comparing options with different legal risk profiles.
- Deciding what to escalate to counsel and when.

Not for: enterprise risk management generally (use `risk-management`) or contract review (use `aiutils-legal-analysis`).

## Procedure
1. Define the decision, activity or transaction and the jurisdictions involved.
2. Identify the legal and regulatory risks with the source of each duty.
3. Rate likelihood and impact with stated criteria; distinguish legal exposure from reputational or operational impact.
4. Identify existing controls and their effectiveness.
5. Propose mitigations and residual risk, with owners.
6. State escalation triggers for counsel or regulators.

## Pitfalls
- Inventing probabilities without a stated basis.
- Treating an unverified legal claim as a risk fact.
- Ignoring regulatory and reputational dimensions.
- Producing a score without explaining assumptions.

## Verification
- Every risk cites its legal or regulatory source.
- Likelihood and impact criteria are stated.
- Residual risk and mitigations have owners.
- The boundary statement is included.
