---
title: "Patent Research"
sidebar_label: "Patent Research"
description: "Search and analyse patents — prior art, claims, families and legal status — via patent-office databases"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Patent Research

Search and analyse patents — prior art, claims, families and legal status — via patent-office databases.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/legal/patent-research` |
| Path | `optional-skills/legal/patent-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `legal`, `patents`, `prior-art`, `search` |
| Related skills | [`intellectual-property-research`](/docs/user-guide/skills/bundled/legal/legal-intellectual-property-research), [`trademark-research`](/docs/user-guide/skills/optional/legal/legal-trademark-research), [`legal-research`](/docs/user-guide/skills/bundled/legal/legal-legal-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Patent Research

The boundary, first: this skill provides legal research and drafting assistance only — not legal advice, and not a substitute for a qualified lawyer or patent attorney. Patent law is jurisdiction-specific: confirm the offices and jurisdictions involved, verify every record against the current authoritative source, and never fabricate case law, statutes, citations or publication numbers — say when a record cannot be verified.

Patent-office databases (USPTO Patent Public Search, PatentsView, EPO Espacenet, WIPO PATENTSCOPE) must be accessible to the user; Elidia's `patents` research source queries granted US patents via PatentsView, but the agent cannot verify that a database, API key or full-text search is configured or that coverage is complete — confirm with the user before giving database-specific steps. The skill works from search results and patent documents the user supplies or names.

## When to Use
- Prior-art searching for an invention or product.
- Reviewing a patent's claims, prosecution history or family.
- Preliminary freedom-to-operate or patent-landscape questions.

Not for: broader IP strategy (use `intellectual-property-research`) or a legal validity opinion.

## Procedure
1. Define the invention, jurisdictions, date range and search concepts.
2. Build keyword and classification (CPC/IPC) queries and search the relevant patent offices.
3. Review titles, abstracts, claims and drawings; retrieve full documents where relevant.
4. Record publication numbers, priority dates, applicants and legal status.
5. Analyse claim scope and compare it with the target invention at a preliminary level.
6. Summarise results and recommend a professional search or counsel before relying on them.

## Pitfalls
- Searching only one office or missing unpublished applications.
- Relying on abstracts instead of claims.
- Treating a preliminary search as a validity or clearance opinion.
- Ignoring patent families, priority dates or legal status.

## Verification
- Searches record database, query, date and coverage.
- Every patent cited has its publication number and status.
- Preliminary conclusions are labelled and referred to counsel.
- The boundary statement is included.
