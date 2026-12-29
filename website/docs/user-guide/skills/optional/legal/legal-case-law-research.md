---
title: "Case Law Research"
sidebar_label: "Case Law Research"
description: "Search and verify case law — citations, reporters and subsequent treatment — via court databases and official sources"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Case Law Research

Search and verify case law — citations, reporters and subsequent treatment — via court databases and official sources.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/legal/case-law-research` |
| Path | `optional-skills/legal/case-law-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `legal`, `case-law`, `research`, `citations` |
| Related skills | [`legal-research`](/docs/user-guide/skills/bundled/legal/legal-legal-research), [`litigation-research-support`](/docs/user-guide/skills/optional/legal/legal-litigation-research-support), [`aiutils-legal-analysis`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-legal-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Case Law Research

The boundary, first: this skill provides legal research and drafting assistance only — not legal advice, and not a substitute for a qualified lawyer. Case law is jurisdiction-specific: confirm the jurisdiction and court, verify every citation against the current authoritative source, and never fabricate case law, statutes, regulations or citations — say when an authority cannot be verified.

A case-law database or official court reporter (CourtListener, a commercial legal database or a court's own judgment site) must be accessible to the user for retrieval; Elidia's `legal` research pack can query CourtListener for US opinions, but the agent cannot verify that a database, API key or subscription is configured or that its coverage is complete — confirm with the user before giving database-specific steps. The skill works from results and documents the user supplies or names.

## When to Use
- Finding cases on a point of law in a jurisdiction.
- Checking whether a case is still good law after later decisions.
- Verifying a citation, reporter reference or docket number.

Not for: general research method (use `legal-research`) or docket and procedural history (use `litigation-research-support`).

## Procedure
1. Define the jurisdiction, court level, date range and legal issue or search terms.
2. Query the appropriate database or official court source; record the database, query and date.
3. Retrieve the full opinion where possible and verify the citation against an official reporter or court copy.
4. Read the holding and separate it from dicta and procedural history.
5. Check subsequent treatment — distinguishing, overruling or amendment — in a citator or later judgments.
6. Summarise the case and note whether it is binding or persuasive.

## Pitfalls
- Relying on a search snippet instead of the opinion text.
- Fabricating or guessing a citation, year or docket number.
- Treating an overruled or distinguished case as current.
- Assuming a database covers all courts in a jurisdiction.

## Verification
- Each case is verified against an official or named authoritative source and dated.
- Subsequent treatment was checked and noted.
- Binding versus persuasive status is stated.
- The boundary statement is included.
