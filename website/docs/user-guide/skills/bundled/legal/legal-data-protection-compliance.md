---
title: "Data Protection Compliance"
sidebar_label: "Data Protection Compliance"
description: "Map data protection obligations — GDPR, DPDP, CCPA and similar — to processing activities and controls"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Data Protection Compliance

Map data protection obligations — GDPR, DPDP, CCPA and similar — to processing activities and controls.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/legal/data-protection-compliance` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `legal`, `data-protection`, `privacy`, `compliance` |
| Related skills | [`cyber-law-research`](/docs/user-guide/skills/bundled/legal/legal-cyber-law-research), [`compliance-auditing`](/docs/user-guide/skills/bundled/legal/legal-compliance-auditing), [`legal-risk-assessment`](/docs/user-guide/skills/bundled/legal/legal-legal-risk-assessment) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Data Protection Compliance

The boundary, first: this skill provides legal research and drafting assistance only — not legal advice, and not a substitute for a qualified lawyer. Data protection law is jurisdiction-specific: confirm the applicable regimes, verify every obligation against the current authoritative source, and never fabricate case law, statutes, regulations or citations — say when an authority cannot be verified.

Knowledge-only: no software is required.

## When to Use
- Assessing a product, process or vendor against data protection law.
- Drafting privacy notices, consent flows, data-processing agreements or retention policies.
- Handling a data subject request or a breach-notification question.

Not for: technical security controls or general compliance audits (use `compliance-auditing`).

## Procedure
1. Identify the applicable jurisdictions, data subjects, data categories and processing purposes.
2. Map processing activities: collection, use, sharing, transfer, retention and deletion.
3. For each regime, list the legal basis, notice, consent, data subject rights, security, breach-notification and cross-border transfer obligations.
4. Compare current practices and documents against those obligations and note gaps.
5. Propose controls, notices and retention changes with owners.
6. Flag where regulator guidance or local counsel is needed, especially for transfers and sensitive data.

## Pitfalls
- Assuming one law's definitions or thresholds apply everywhere.
- Confusing controller and processor duties or ignoring sub-processors.
- Treating a policy document as proof of compliance.
- Missing breach-notification deadlines or transfer mechanisms.

## Verification
- Applicable regimes, data categories and roles are stated explicitly.
- Every obligation is tied to a provision or authoritative guidance.
- Gaps have proposed owners and next steps.
- The boundary statement is included.
