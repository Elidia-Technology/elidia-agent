---
title: "Medical Imaging Analysis — Research medical imaging findings — modalities, interpretation and clinical validation"
sidebar_label: "Medical Imaging Analysis"
description: "Research medical imaging findings — modalities, interpretation and clinical validation"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Medical Imaging Analysis

Research medical imaging findings — modalities, interpretation and clinical validation.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/medical/medical-imaging-analysis` |
| Path | `optional-skills/medical/medical-imaging-analysis` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `imaging`, `radiology`, `diagnostics`, `research` |
| Related skills | [`cancer-detection-research`](/docs/user-guide/skills/optional/medical/medical-cancer-detection-research), [`medical-diagnosis-research-support`](/docs/user-guide/skills/bundled/medical/medical-medical-diagnosis-research-support), [`aiutils-medical-research`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-medical-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Medical Imaging Analysis

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician or radiologist. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information. Treat imaging and diagnostic outputs as research findings requiring clinical validation.

Imaging files, viewers and analysis software or AI models must be provided or configured by the user; the agent cannot verify that a dataset, model or viewer is installed, validated or cleared for clinical use — confirm with the user before giving tool-specific steps. Work from de-identified images only.

## When to Use
- Planning or interpreting a research review of medical imaging findings.
- Describing modalities, acquisition and image-analysis methods at a research level.
- Preparing questions or a summary for radiologist or clinician review.

Not for: making a diagnostic call (this skill never diagnoses), cancer screening policy (use `cancer-detection-research`), or clinical research appraisal (use `clinical-research-analysis`).

## Procedure
1. Confirm the modality, body site, indication and research question.
2. Check de-identification and permitted use of the images or datasets.
3. Describe acquisition and analysis methods: modality, protocol, preprocessing, model or reader.
4. Summarise findings from the literature or the supplied report, citing sources.
5. State limitations: resolution, artefacts, reader variability, dataset shift and validation.
6. Flag every finding as a research observation requiring clinical validation.
7. Avoid diagnostic conclusions; refer to a radiologist or licensed clinician.

## Pitfalls
- Presenting an imaging interpretation as a clinical diagnosis.
- Using an unvalidated model or dataset as if it were cleared.
- Ignoring artefacts, resolution limits or reader variability.
- Assuming a model performs the same across populations and scanners.
- Exposing identifiable patient images or metadata.

## Verification
- Modality, site and question are recorded with sources.
- De-identification and permitted use are confirmed.
- Findings are labelled research observations needing clinical validation.
- Limitations and validation status are stated.
- The boundary statement is included.
