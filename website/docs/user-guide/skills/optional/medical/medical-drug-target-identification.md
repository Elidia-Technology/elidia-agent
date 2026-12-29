---
title: "Drug Target Identification — Identify and validate drug targets — genetics, expression and tractability evidence"
sidebar_label: "Drug Target Identification"
description: "Identify and validate drug targets — genetics, expression and tractability evidence"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Drug Target Identification

Identify and validate drug targets — genetics, expression and tractability evidence.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/medical/drug-target-identification` |
| Path | `optional-skills/medical/drug-target-identification` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `drug-discovery`, `target`, `genomics`, `research` |
| Related skills | [`drug-repurposing-research`](/docs/user-guide/skills/optional/medical/medical-drug-repurposing-research), [`therapeutic-candidate-evaluation`](/docs/user-guide/skills/bundled/medical/medical-therapeutic-candidate-evaluation), [`drug-discovery`](/docs/user-guide/skills/optional/research/research-drug-discovery), [`molecular-biology-research`](/docs/user-guide/skills/bundled/medical/medical-molecular-biology-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Drug Target Identification

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Target databases and datasets (ChEMBL, UniProt, OpenTargets, DepMap, GWAS catalogues) must be accessible to the user; Elidia's `research_sources` pack can query ChEMBL, UniProt, RCSB PDB and PubMed/Europe PMC, but the agent cannot verify that other databases, API keys or datasets are configured or that coverage is complete — confirm with the user before giving database-specific steps. Work from results the user supplies or names.

## When to Use
- Building a target hypothesis from genetic, expression and pathway evidence.
- Comparing candidate targets by human genetic support and tractability.
- Preparing a target-validation plan for research.

Not for: compound screening and medicinal chemistry (use `drug-discovery`), repositioning an existing drug (use `drug-repurposing-research`), or evaluating a candidate therapy (use `therapeutic-candidate-evaluation`).

## Procedure
1. Define the disease, population and the biological question the target must answer.
2. Gather genetic evidence (GWAS, rare variants), expression and perturbation evidence.
3. Check target identity, isoforms and species conservation in curated databases.
4. Assess tractability: modality, binding pockets, known ligands, safety liabilities.
5. Record evidence strength and direction; flag conflicting or negative evidence.
6. Summarise candidates with rationale and note what validation is still required.
7. Cite database identifiers, versions and dates.

## Pitfalls
- Treating association with a disease as proof of causation.
- Ignoring safety liabilities or broad essential-gene effects.
- Mixing curated and predicted annotations without labelling them.
- Overstating tractability from model predictions alone.
- Citing database records without identifiers, versions or dates.

## Verification
- Each candidate cites genetic, expression and database evidence with identifiers.
- Evidence direction and contradictions are recorded.
- Tractability and safety liabilities are assessed separately from efficacy.
- Required validation experiments are stated.
- The boundary statement is included.
