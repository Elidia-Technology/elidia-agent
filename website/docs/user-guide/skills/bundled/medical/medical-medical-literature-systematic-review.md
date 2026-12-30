---
title: "Medical Literature Systematic Review"
sidebar_label: "Medical Literature Systematic Review"
description: "Plan and conduct a systematic review — search strategy, screening, extraction, synthesis"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Medical Literature Systematic Review

Plan and conduct a systematic review — search strategy, screening, extraction, synthesis.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/medical/medical-literature-systematic-review` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `systematic-review`, `literature`, `methodology`, `evidence` |
| Related skills | [`clinical-research-analysis`](/docs/user-guide/skills/bundled/medical/medical-clinical-research-analysis), [`clinical-trial-research`](/docs/user-guide/skills/optional/medical/medical-clinical-trial-research), [`aiutils-medical-research`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-medical-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Medical Literature Systematic Review

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Knowledge-only: no software is required.

## When to Use
- Planning a systematic review or scoping review on a clinical question.
- Designing a reproducible search strategy and screening process.
- Extracting, synthesising and grading evidence with PRISMA-style reporting.

Not for: appraising a single study (use `clinical-research-analysis`), searching trial registries (use `clinical-trial-research`), or a quick literature summary (use `aiutils-medical-research`).

## Procedure
1. Register or state the protocol: question, PICO, inclusion and exclusion criteria.
2. Design the search strategy with databases, dates, terms and filters; record the exact query.
3. Screen titles/abstracts and full texts in duplicate; record reasons for exclusion.
4. Extract study characteristics, outcomes and risk of bias into a structured table.
5. Synthesise findings: narrative or meta-analysis where appropriate, with heterogeneity.
6. Grade certainty of evidence and state limitations and publication bias.
7. Report the PRISMA flow counts and cite every included study by identifier.

## Pitfalls
- A search strategy that is not reproducible or omits databases.
- Single-reviewer screening without verification.
- Selective inclusion or excluding negative studies.
- Combining heterogeneous studies without assessing heterogeneity.
- Inventing citations, identifiers or PRISMA counts.

## Verification
- Protocol, criteria and exact search strings are recorded.
- Screening and exclusion counts reconcile with the PRISMA flow.
- Extraction table and risk-of-bias assessment are complete.
- Certainty of evidence and limitations are stated.
- The boundary statement is included.
