---
title: "Therapeutic Candidate Evaluation — Evaluate therapeutic candidates — efficacy, safety, novelty and evidence quality"
sidebar_label: "Therapeutic Candidate Evaluation"
description: "Evaluate therapeutic candidates — efficacy, safety, novelty and evidence quality"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Therapeutic Candidate Evaluation

Evaluate therapeutic candidates — efficacy, safety, novelty and evidence quality.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/medical/therapeutic-candidate-evaluation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `medical`, `therapeutics`, `evaluation`, `drug-discovery`, `evidence` |
| Related skills | [`drug-target-identification`](/docs/user-guide/skills/optional/medical/medical-drug-target-identification), [`drug-repurposing-research`](/docs/user-guide/skills/optional/medical/medical-drug-repurposing-research), [`pharmacology-research`](/docs/user-guide/skills/bundled/medical/medical-pharmacology-research), [`toxicology-research`](/docs/user-guide/skills/bundled/medical/medical-toxicology-research) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Therapeutic Candidate Evaluation

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Knowledge-only: no software is required.

## When to Use
- Comparing therapeutic candidates on efficacy, safety, novelty and evidence quality.
- Building a structured evaluation for a research or portfolio decision.
- Identifying gaps in the evidence for a candidate.

Not for: identifying targets (use `drug-target-identification`), repurposing search (use `drug-repurposing-research`), or hazard and dose-response review (use `toxicology-research`).

## Procedure
1. Define the indication, comparator and decision criteria with weights.
2. For each candidate, gather target rationale, mechanism and preclinical evidence.
3. Summarise clinical evidence: phase, endpoints, effect size, population and status.
4. Review safety: adverse events, liabilities and regulatory status.
5. Assess novelty, IP landscape and competitive position where evidence exists.
6. Score or rank candidates transparently; show the criteria and uncertainty.
7. State evidence gaps and the experiments or trials still required.

## Pitfalls
- Comparing candidates at different development stages without adjustment.
- Treating preclinical or early-phase results as clinical efficacy.
- Ignoring safety, formulation or manufacturing constraints.
- Using a score without showing criteria and uncertainty.
- Inventing trial data, status or regulatory designations.

## Verification
- Evaluation criteria and weights are stated up front.
- Each candidate's evidence cites identifiers, phase and date.
- Efficacy, safety and novelty are assessed separately.
- Evidence gaps and required next steps are listed.
- The boundary statement is included.
