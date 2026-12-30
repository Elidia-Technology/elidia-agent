---
title: "Medical Data Analysis — Analyse de-identified health and clinical data — cohorts, outcomes and bias"
sidebar_label: "Medical Data Analysis"
description: "Analyse de-identified health and clinical data — cohorts, outcomes and bias"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Medical Data Analysis

Analyse de-identified health and clinical data — cohorts, outcomes and bias.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/medical/medical-data-analysis` |
| Path | `optional-skills/medical/medical-data-analysis` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `data`, `statistics`, `clinical`, `analysis` |
| Related skills | [`clinical-research-analysis`](/docs/user-guide/skills/bundled/medical/medical-clinical-research-analysis), [`biomarker-discovery`](/docs/user-guide/skills/optional/medical/medical-biomarker-discovery), [`epidemiology-research`](/docs/user-guide/skills/optional/medical/medical-epidemiology-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Medical Data Analysis

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Analysis environments (Python, R, SQL, statistical packages) and datasets must be provided or made accessible by the user; the agent cannot verify that a dataset, codebook, environment or analysis script is configured or complete — confirm with the user before giving environment-specific steps. Work only on de-identified data supplied by the user.

## When to Use
- Planning or interpreting analysis of a de-identified clinical or health dataset.
- Checking cohort definition, missing data, confounding and statistical assumptions.
- Summarising outcomes and their uncertainty for a research question.

Not for: appraising published studies (use `clinical-research-analysis`), discovering biomarkers (use `biomarker-discovery`), or population-level studies (use `epidemiology-research`).

## Procedure
1. Confirm the research question, data source, de-identification status and permitted use.
2. Define the cohort, exposures, outcomes and time windows before looking at results.
3. Inspect data quality: missingness, duplicates, coding, outliers and units.
4. Choose methods that fit the design (descriptive, regression, survival, causal where justified).
5. Report effect sizes with confidence intervals, and separate prespecified from exploratory analyses.
6. State limitations, residual confounding and what would change the conclusion.
7. Do not publish or reuse identifying data; keep outputs aggregated.

## Pitfalls
- Working on identifiable data or leaking it into logs and outputs.
- Changing cohort or outcome definitions after seeing results.
- Ignoring missing-data mechanisms and multiple comparisons.
- Confusing correlation with causation in observational data.
- Reporting a point estimate without uncertainty.

## Verification
- Data source, de-identification and permitted use are recorded.
- Cohort, exposures and outcomes are defined before analysis.
- Missingness, confounding and limitations are stated.
- Results include uncertainty and are separated into prespecified and exploratory.
- The boundary statement is included.
