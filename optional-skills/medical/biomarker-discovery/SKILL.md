---
name: biomarker-discovery
description: "Discover and evaluate biomarkers — association, validation and clinical utility."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [medical, biomarker, discovery, validation, research]
    related_skills: [bioinformatics, proteomics-research, cancer-detection-research, clinical-research-analysis]
    category: medical
    requires_toolsets: [terminal]
---

# Biomarker Discovery

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information. Treat biomarker and diagnostic outputs as research findings requiring clinical validation.

Biomarker datasets, omics pipelines and statistical software must be installed or supplied by the user; the agent cannot verify that a dataset, pipeline or reference database is configured or complete — confirm with the user before giving tool-specific steps. Work from files the user supplies or the `bioinformatics` skill gateway.

## When to Use
- Planning biomarker discovery from omics or clinical datasets.
- Reviewing evidence for a candidate biomarker's association and validation.
- Assessing clinical utility and study-design requirements.

Not for: general omics pipelines (use `bioinformatics`), proteomics methods (use `proteomics-research`), or detection screening evidence (use `cancer-detection-research`).

## Procedure
1. Define the biomarker question: diagnosis, prognosis, prediction or monitoring.
2. Confirm data provenance, cohort independence, de-identification and permitted use.
3. Review discovery evidence: association, effect size, multiplicity and replication.
4. Check validation evidence: independent cohorts, assay standardisation and calibration.
5. Assess clinical utility beyond association (decision impact, added value).
6. Separate discovery, validation and clinical-utility evidence explicitly.
7. State the prospective studies or validation still required.

## Pitfalls
- Calling a discovery association a validated biomarker.
- Reusing the discovery cohort as "validation".
- Ignoring multiplicity, batch effects or preanalytical variation.
- Assuming a biomarker improves outcomes without clinical-utility evidence.
- Running unverified pipelines or leaking identifiable data.

## Verification
- Discovery, validation and utility evidence are reported separately.
- Cohorts, sample sizes and independence are stated.
- Multiplicity and bias controls are recorded.
- Required validation studies are identified.
- The boundary statement is included.
