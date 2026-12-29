---
title: "Drug Repurposing Research — Research drug repurposing opportunities — existing drugs, new indications and evidence"
sidebar_label: "Drug Repurposing Research"
description: "Research drug repurposing opportunities — existing drugs, new indications and evidence"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Drug Repurposing Research

Research drug repurposing opportunities — existing drugs, new indications and evidence.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/medical/drug-repurposing-research` |
| Path | `optional-skills/medical/drug-repurposing-research` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `drug-discovery`, `repurposing`, `pharmacology`, `research` |
| Related skills | [`drug-target-identification`](/docs/user-guide/skills/optional/medical/medical-drug-target-identification), [`therapeutic-candidate-evaluation`](/docs/user-guide/skills/bundled/medical/medical-therapeutic-candidate-evaluation), [`drug-discovery`](/docs/user-guide/skills/optional/research/research-drug-discovery), [`pharmacology-research`](/docs/user-guide/skills/bundled/medical/medical-pharmacology-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Drug Repurposing Research

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Drug and disease databases (ChEMBL, ClinicalTrials.gov, OpenFDA, literature indexes) must be accessible to the user; Elidia's `research_sources` pack can query ChEMBL, ClinicalTrials.gov, OpenFDA and PubMed/Europe PMC, but the agent cannot verify that other databases, API keys or datasets are configured or that coverage is complete — confirm with the user before giving database-specific steps.

## When to Use
- Looking for existing approved or investigational drugs with evidence for a new indication.
- Reviewing mechanistic, clinical or observational evidence for a repurposing hypothesis.
- Prioritising repurposing candidates for research.

Not for: de novo target selection (use `drug-target-identification`), compound optimisation (use `drug-discovery`), or candidate evaluation against criteria (use `therapeutic-candidate-evaluation`).

## Procedure
1. Define the new indication, mechanism hypothesis and scope.
2. Identify candidate drugs from approved lists, ChEMBL and trial registries.
3. Gather evidence: mechanism, preclinical, observational and trial data, with identifiers.
4. Note safety, dosing, formulation and interaction considerations from labels and literature.
5. Assess evidence quality and gaps; separate hypothesis from clinical evidence.
6. Prioritise candidates with rationale and state the next experiment or trial needed.
7. Flag that repurposing still requires regulatory and clinical validation.

## Pitfalls
- Assuming an approved drug is safe for a new indication without evidence.
- Relying on anecdotal or case-report evidence as proof of efficacy.
- Ignoring negative or failed trial evidence.
- Confusing mechanism plausibility with clinical benefit.
- Citing identifiers without verifying them.

## Verification
- Every candidate cites drug and indication evidence with identifiers.
- Safety, dosing and interaction evidence is recorded.
- Evidence quality and gaps are stated.
- Required validation and regulatory steps are flagged.
- The boundary statement is included.
