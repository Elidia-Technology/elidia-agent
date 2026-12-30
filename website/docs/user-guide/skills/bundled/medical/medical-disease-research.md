---
title: "Disease Research — Research a disease — epidemiology, mechanisms, diagnosis and management evidence"
sidebar_label: "Disease Research"
description: "Research a disease — epidemiology, mechanisms, diagnosis and management evidence"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Disease Research

Research a disease — epidemiology, mechanisms, diagnosis and management evidence.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/medical/disease-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `disease`, `research`, `literature`, `evidence` |
| Related skills | [`disease-mechanism-analysis`](/docs/user-guide/skills/bundled/medical/medical-disease-mechanism-analysis), [`epidemiology-research`](/docs/user-guide/skills/optional/medical/medical-epidemiology-research), [`medical-literature-systematic-review`](/docs/user-guide/skills/bundled/medical/medical-medical-literature-systematic-review), [`aiutils-medical-research`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-medical-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Disease Research

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Knowledge-only: no software is required.

## When to Use
- Building a structured research overview of a named disease or condition.
- Gathering current evidence on epidemiology, diagnosis and management.
- Preparing background for a clinician discussion or a research proposal.

Not for: deep mechanism analysis (use `disease-mechanism-analysis`), population statistics (use `epidemiology-research`), or a systematic review (use `medical-literature-systematic-review`).

## Procedure
1. Define the disease, population, context and the question the overview must answer.
2. Search peer-reviewed literature, guidelines and authoritative registries; record identifiers and dates.
3. Summarise epidemiology: incidence, prevalence, risk factors and burden.
4. Summarise mechanisms at a high level, citing reviews and primary sources.
5. Summarise diagnosis and management from current guidelines, noting variation by setting.
6. Separate established findings from hypotheses, contested claims and areas of uncertainty.
7. List open questions and where clinical judgement is required.

## Pitfalls
- Presenting treatment options as personal medical advice.
- Citing outdated guidelines without checking the current version.
- Treating a single study or case report as settled evidence.
- Omitting uncertainty, population differences or access constraints.
- Inventing citations or identifiers — say when one cannot be verified.

## Verification
- Every key claim is tied to a cited source and date.
- Epidemiology figures name their source and population.
- Diagnosis and management follow current guideline sources.
- Established findings and hypotheses are separated.
- The boundary statement is included.
