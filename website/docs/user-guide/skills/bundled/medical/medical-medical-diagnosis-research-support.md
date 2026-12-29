---
title: "Medical Diagnosis Research Support — Research support for diagnostic questions — evidence and criteria, not a diagnosis"
sidebar_label: "Medical Diagnosis Research Support"
description: "Research support for diagnostic questions — evidence and criteria, not a diagnosis"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Medical Diagnosis Research Support

Research support for diagnostic questions — evidence and criteria, not a diagnosis.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/medical/medical-diagnosis-research-support` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `diagnosis`, `research`, `evidence`, `support` |
| Related skills | [`differential-diagnosis-research-support`](/docs/user-guide/skills/bundled/medical/medical-differential-diagnosis-research-support), [`disease-research`](/docs/user-guide/skills/bundled/medical/medical-disease-research), [`aiutils-medical-research`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-medical-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Medical Diagnosis Research Support

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information. Treat imaging and diagnostic outputs as research findings requiring clinical validation.

Knowledge-only: no software is required.

## When to Use
- Researching the diagnostic criteria and test characteristics for a condition.
- Gathering evidence about how a condition is evaluated, for a clinician discussion.
- Preparing research notes on diagnostic tests and their limitations.

Not for: telling a user what condition they have (never diagnose), comparing candidate diagnoses (use `differential-diagnosis-research-support`), or general disease overviews (use `disease-research`).

## Procedure
1. Restate the research question and the population or setting; do not ask for or record identifiable health information.
2. Search guidelines, systematic reviews and authoritative sources for diagnostic criteria.
3. Summarise test characteristics: sensitivity, specificity, predictive values and their context.
4. Note how criteria vary by age, setting, comorbidities and guideline body.
5. Separate what the evidence establishes from hypotheses or contested practice.
6. State clearly that this is research support, not a diagnosis, and refer to a licensed clinician.
7. Flag urgent presentations and advise immediate medical care rather than research.

## Pitfalls
- Concluding that a user has or does not have a condition.
- Quoting test accuracy without the prevalence or setting it applies to.
- Presenting one guideline as universal.
- Asking for or storing identifying health details.
- Inventing citations or criteria not found in a source.

## Verification
- The answer states it is research support and not a diagnosis.
- Diagnostic criteria and test characteristics cite their source and context.
- Established evidence and hypotheses are separated.
- Sensitive health information is not collected or exposed.
- The boundary statement is included.
