---
title: "Litigation Research Support"
sidebar_label: "Litigation Research Support"
description: "Support litigation research — dockets, filings, parties, procedural history and precedent by forum"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Litigation Research Support

Support litigation research — dockets, filings, parties, procedural history and precedent by forum.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/legal/litigation-research-support` |
| Path | `optional-skills/legal/litigation-research-support` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `legal`, `litigation`, `dockets`, `research` |
| Related skills | [`case-law-research`](/docs/user-guide/skills/optional/legal/legal-case-law-research), [`legal-risk-assessment`](/docs/user-guide/skills/bundled/legal/legal-legal-risk-assessment), [`searxng-search`](/docs/user-guide/skills/optional/research/research-searxng-search) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Litigation Research Support

The boundary, first: this skill provides legal research and drafting assistance only — not legal advice, and not a substitute for a qualified lawyer. Litigation records are jurisdiction- and forum-specific: confirm the forum and case details, verify every record against the current authoritative source, and never fabricate case law, statutes, citations or docket entries — say when a record cannot be verified.

Court docket systems, filing repositories or litigation-analytics databases (PACER, a national court portal or a commercial provider) must be accessible to the user; the agent cannot verify that access, fees or credentials are configured or that coverage is complete — confirm with the user before giving database-specific steps. The skill works from docket records, filings and descriptions the user supplies.

## When to Use
- Researching a party, company or case in litigation.
- Reconstructing procedural history, filings or key dates.
- Identifying prior litigation or counsel for a matter.

Not for: legal precedent analysis (use `case-law-research`) or court filing strategy.

## Procedure
1. Identify the forum, jurisdiction, case name or number, parties and time period.
2. Search the relevant docket or court system and record the source and search date.
3. Collect the docket entries, key filings and procedural milestones.
4. Verify party names, counsel, case status and outcomes from official records.
5. Summarise findings with references to docket entries and flag gaps.
6. Note where a paid or sealed record, or local counsel, is needed.

## Pitfalls
- Treating a third-party litigation summary as an official record.
- Missing sealed, transferred or consolidated cases.
- Confusing similarly named parties or cases.
- Paying for records without the user's approval.

## Verification
- Every docket fact is linked to a record and source.
- Search date and database coverage are recorded.
- Gaps or inaccessible records are disclosed.
- The boundary statement is included.
