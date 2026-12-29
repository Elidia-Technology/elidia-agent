---
title: "Legal Research"
sidebar_label: "Legal Research"
description: "Find, verify and synthesise legal authorities — statutes, cases and guidance — for a stated jurisdiction"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Legal Research

Find, verify and synthesise legal authorities — statutes, cases and guidance — for a stated jurisdiction.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/legal/legal-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `legal`, `research`, `methodology`, `authorities` |
| Related skills | [`aiutils-legal-analysis`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-legal-analysis), [`case-law-research`](/docs/user-guide/skills/optional/legal/legal-case-law-research), [`indian-law-research`](/docs/user-guide/skills/bundled/legal/legal-indian-law-research), [`international-law-research`](/docs/user-guide/skills/bundled/legal/legal-international-law-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Legal Research

The boundary, first: this skill provides legal research and drafting assistance only — not legal advice, and not a substitute for a qualified lawyer. Law is jurisdiction-specific: confirm the governing jurisdiction, verify every rule against the current authoritative source, and never fabricate case law, statutes, regulations or citations — say when an authority cannot be verified.

Knowledge-only: no software is required.

## When to Use
- Starting research on a legal question where the jurisdiction is known or needs to be established.
- Checking whether an authority exists, is current and has not been overruled or repealed.
- Building an issue-spotting outline or research memo before consulting counsel.

Not for: contract review (use `aiutils-legal-analysis`), case-database retrieval steps (use `case-law-research`) or a specific legal system (use `indian-law-research` or `international-law-research`).

## Procedure
1. Frame the question: facts, legal issue, parties, jurisdiction, governing law and the date that matters.
2. Identify the hierarchy of authority for that jurisdiction — constitution, statute, regulation, case law, guidance — and the primary source that publishes each.
3. Search primary sources first; use secondary sources only to find and explain primary authority.
4. Verify each authority exists, is current and has not been amended, overruled or repealed; record the version and date consulted.
5. Separate binding from persuasive authority and holding from dicta.
6. Synthesise: state the rule, apply it to the facts, and note contrary authority and open questions.
7. List assumptions and every point that requires a qualified lawyer.

## Pitfalls
- Treating a secondary summary as the authority instead of checking the primary text.
- Citing a case or section from memory or from an unverified summary.
- Ignoring jurisdiction, effective date or later amendments.
- Presenting analysis as legal advice.

## Verification
- Every cited authority was located in a primary or named authoritative source and dated.
- Jurisdiction and assumptions are stated explicitly.
- Contrary or unresolved authority is disclosed.
- The boundary statement is included in the answer.
