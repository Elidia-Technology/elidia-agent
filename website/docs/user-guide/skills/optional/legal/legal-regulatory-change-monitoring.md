---
title: "Regulatory Change Monitoring"
sidebar_label: "Regulatory Change Monitoring"
description: "Monitor and summarise regulatory changes — proposed rules, final rules, guidance and effective dates"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Regulatory Change Monitoring

Monitor and summarise regulatory changes — proposed rules, final rules, guidance and effective dates.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/legal/regulatory-change-monitoring` |
| Path | `optional-skills/legal/regulatory-change-monitoring` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `legal`, `regulatory`, `monitoring`, `compliance` |
| Related skills | [`policy-analysis`](/docs/user-guide/skills/bundled/legal/legal-policy-analysis), [`compliance-auditing`](/docs/user-guide/skills/bundled/legal/legal-compliance-auditing), [`legal-risk-assessment`](/docs/user-guide/skills/bundled/legal/legal-legal-risk-assessment) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Regulatory Change Monitoring

The boundary, first: this skill provides legal research and drafting assistance only — not legal advice, and not a substitute for a qualified lawyer. Regulation is jurisdiction-specific: confirm the jurisdictions and regulators, verify every change against the current authoritative source, and never fabricate case law, statutes, regulations or citations — say when a change cannot be verified.

Regulatory feeds or databases (the US Federal Register, EUR-Lex, regulator newsletters or a subscription service) must be accessible to the user; Elidia's `legal` research pack can query the Federal Register API for US federal documents, but the agent cannot verify that other feeds, API keys or subscriptions are configured or that coverage is complete — confirm with the user before giving source-specific steps. The skill works from documents the user supplies or names.

## When to Use
- Setting up or running monitoring of regulatory changes for a sector or jurisdiction.
- Summarising recent proposed or final rules and their effect.
- Tracking effective dates, comment deadlines and transition periods.

Not for: in-depth policy analysis (use `policy-analysis`) or auditing compliance (use `compliance-auditing`).

## Procedure
1. Define the jurisdictions, regulators, sectors and topics to monitor, and the review cadence.
2. Identify authoritative feeds for each source (official gazettes, regulator publications, alert services).
3. Collect recent documents and classify them: proposed, final, guidance, enforcement or consultation.
4. Summarise what changed, who it affects, key dates and comment deadlines.
5. Assess relevance to the organisation's obligations and flag action items.
6. Record sources, dates and any coverage gaps; update the obligation register.

## Pitfalls
- Relying on news summaries instead of the official document.
- Missing effective dates, transition periods or comment deadlines.
- Assuming a feed covers every relevant regulator.
- Treating a proposed rule as already binding.

## Verification
- Each change links to the official source and date.
- Status (proposed, final or guidance) and dates are stated.
- Relevance and action items are recorded with owners.
- The boundary statement is included.
