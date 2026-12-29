---
title: "Clinical Research Analysis — Appraise clinical studies and trials — design, endpoints, bias and effect size"
sidebar_label: "Clinical Research Analysis"
description: "Appraise clinical studies and trials — design, endpoints, bias and effect size"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Clinical Research Analysis

Appraise clinical studies and trials — design, endpoints, bias and effect size.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/medical/clinical-research-analysis` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `clinical`, `research`, `appraisal`, `evidence` |
| Related skills | [`clinical-trial-research`](/docs/user-guide/skills/optional/medical/medical-clinical-trial-research), [`medical-literature-systematic-review`](/docs/user-guide/skills/bundled/medical/medical-medical-literature-systematic-review), [`aiutils-medical-research`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-medical-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Clinical Research Analysis

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Knowledge-only: no software is required.

## When to Use
- Appraising a clinical study or trial for a stated clinical question.
- Comparing studies by design, population, endpoints and effect size.
- Building an evidence table before a guideline discussion or a clinician review.

Not for: finding registered trials (use `clinical-trial-research`), a full systematic review (use `medical-literature-systematic-review`), or general biomedical summaries (use `aiutils-medical-research`).

## Procedure
1. Frame the question with a PICO structure: population, intervention, comparator, outcome.
2. Record each study's design (RCT, cohort, case-control, case series), setting and dates.
3. Extract sample size, eligibility, endpoints (primary vs secondary) and follow-up.
4. Assess risk of bias: randomisation, blinding, attrition, selective reporting, funding.
5. Report effect sizes with confidence intervals and absolute numbers, not p-values alone.
6. Grade the overall certainty and state what the evidence does not establish.
7. List open questions for a clinician or a researcher.

## Pitfalls
- Treating statistical significance as clinical importance.
- Mixing primary endpoints with post-hoc or surrogate endpoints.
- Ignoring small samples, short follow-up or high attrition.
- Generalising a result beyond the studied population.
- Accepting an unverified citation or identifier — say when it cannot be checked.

## Verification
- Every study is cited with its identifier (PMID/DOI/NCT) and dated.
- Design, population, endpoints and effect sizes are recorded for each study.
- Risk-of-bias judgements are stated with their basis.
- Established findings and hypotheses are clearly separated.
- The boundary statement is included.
