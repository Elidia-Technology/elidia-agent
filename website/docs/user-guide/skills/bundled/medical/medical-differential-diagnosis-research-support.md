---
title: "Differential Diagnosis Research Support — Structure differential-diagnosis research — compare hypotheses and evidence"
sidebar_label: "Differential Diagnosis Research Support"
description: "Structure differential-diagnosis research — compare hypotheses and evidence"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Differential Diagnosis Research Support

Structure differential-diagnosis research — compare hypotheses and evidence.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/medical/differential-diagnosis-research-support` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `differential`, `diagnosis`, `research`, `evidence` |
| Related skills | [`medical-diagnosis-research-support`](/docs/user-guide/skills/bundled/medical/medical-medical-diagnosis-research-support), [`disease-research`](/docs/user-guide/skills/bundled/medical/medical-disease-research), [`clinical-research-analysis`](/docs/user-guide/skills/bundled/medical/medical-clinical-research-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Differential Diagnosis Research Support

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information. Treat imaging and diagnostic outputs as research findings requiring clinical validation.

Knowledge-only: no software is required.

## When to Use
- Structuring a differential list for research or education, not for patient care.
- Comparing evidence for candidate conditions against a described presentation.
- Preparing questions for a clinician about diagnostic possibilities.

Not for: deciding a user's diagnosis (never diagnose), single-condition criteria (use `medical-diagnosis-research-support`), or appraising a trial (use `clinical-research-analysis`).

## Procedure
1. Frame the research scenario in general terms; do not collect identifying details.
2. List candidate conditions from authoritative sources and note red flags that need urgent care.
3. For each candidate, record supporting and opposing features from the literature.
4. Note distinguishing tests, their limitations and the evidence behind them.
5. Rank candidates only as a research exercise, with reasoning and uncertainty stated.
6. State clearly that the list is research support, not a diagnosis, and refer to a licensed clinician.
7. Flag urgent or emergency features and advise immediate medical care first.

## Pitfalls
- Ranking candidates as if confirming a diagnosis.
- Missing urgent or life-threatening possibilities.
- Treating a rare condition as likely without evidence.
- Relying on a single case report or anecdote.
- Collecting or retaining identifying patient details.

## Verification
- The output is labelled research support, not a diagnosis.
- Each candidate cites evidence and states uncertainty.
- Red flags and urgent-care advice are included.
- Sensitive health information is protected.
- The boundary statement is included.
