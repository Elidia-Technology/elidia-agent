---
name: clinical-research-analysis
description: "Appraise clinical studies and trials — design, endpoints, bias and effect size."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [medical, clinical, research, appraisal, evidence]
    related_skills: [clinical-trial-research, medical-literature-systematic-review, aiutils-medical-research]
    category: medical
---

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
