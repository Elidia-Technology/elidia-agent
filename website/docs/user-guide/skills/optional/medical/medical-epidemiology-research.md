---
title: "Epidemiology Research — Epidemiology research — incidence, risk factors, study design and public health"
sidebar_label: "Epidemiology Research"
description: "Epidemiology research — incidence, risk factors, study design and public health"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Epidemiology Research

Epidemiology research — incidence, risk factors, study design and public health.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/medical/epidemiology-research` |
| Path | `optional-skills/medical/epidemiology-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `epidemiology`, `public-health`, `statistics`, `research` |
| Related skills | [`disease-research`](/docs/user-guide/skills/bundled/medical/medical-disease-research), [`clinical-research-analysis`](/docs/user-guide/skills/bundled/medical/medical-clinical-research-analysis), [`medical-data-analysis`](/docs/user-guide/skills/optional/medical/medical-medical-data-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Epidemiology Research

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Population datasets and statistical software (health surveys, registries, R/Python) must be accessible to or supplied by the user; the agent cannot verify that a dataset, codebook or environment is configured or complete — confirm with the user before giving dataset-specific steps. Work only with de-identified or aggregate data.

## When to Use
- Researching incidence, prevalence, risk factors and burden of disease.
- Reviewing study design and bias in population health evidence.
- Summarising public-health evidence for a research question.

Not for: appraising clinical trials (use `clinical-research-analysis`), analysing individual clinical datasets (use `medical-data-analysis`), or disease overviews (use `disease-research`).

## Procedure
1. Define the population, exposure, outcome, setting and time period.
2. Identify data sources and studies: surveys, registries, cohort and case-control designs.
3. Assess representativeness, case definitions and measurement error.
4. Review confounding, selection bias and causal-inference assumptions.
5. Report rates with confidence intervals and age-standardisation where relevant.
6. Separate observed associations from causal claims and hypotheses.
7. Note data gaps, reporting delays and limitations.

## Pitfalls
- Confusing association with causation in observational data.
- Ignoring case-definition changes, reporting delays or surveillance gaps.
- Comparing rates across populations without standardisation.
- Treating a convenience sample as representative.
- Using identifiable data or leaking it in outputs.

## Verification
- Population, outcome and time period are defined.
- Data sources and case definitions are recorded.
- Rates include uncertainty and standardisation notes.
- Associations and causal claims are separated.
- The boundary statement is included.
