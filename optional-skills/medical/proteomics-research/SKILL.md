---
name: proteomics-research
description: "Proteomics research — protein identification, abundance and modification analysis."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [medical, proteomics, proteins, mass-spectrometry, research]
    related_skills: [bioinformatics, molecular-biology-research, biomarker-discovery]
    category: medical
    requires_toolsets: [terminal]
---

# Proteomics Research

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Proteomics software, search engines and datasets (MaxQuant, FragPipe, DIA-NN, spectral libraries) must be installed or supplied by the user; the agent cannot verify that tools, databases or raw data are configured or that a search is complete — confirm with the user before giving tool-specific steps. Work from files the user supplies or from the `bioinformatics` skill gateway.

## When to Use
- Planning a proteomics experiment or analysis workflow.
- Interpreting protein identification, quantification or modification results.
- Reviewing proteomics evidence for a biomarker or mechanism question.

Not for: general sequence and variant pipelines (use `bioinformatics`), biomarker validation (use `biomarker-discovery`), or gene/protein literature summaries (use `molecular-biology-research`).

## Procedure
1. Define the sample type, biological question and quantitative design.
2. Confirm data provenance, controls, replicates and acquisition mode (DDA/DIA).
3. Record search settings, database version, false-discovery rate and normalisation.
4. Interpret identification and differential abundance with effect sizes and confidence.
5. Assess missingness, batch effects and multiple-testing correction.
6. Separate discovery findings from validation; flag post-translational modifications as hypotheses unless validated.
7. State what independent validation is required.

## Pitfalls
- Treating a spectral match as proof of protein function.
- Ignoring FDR thresholds, missing values or batch effects.
- Over-interpreting modification site localisation.
- Assuming a discovery result replicates in an independent cohort.
- Running tools the user has not confirmed are installed.

## Verification
- Acquisition mode, search settings, database version and FDR are recorded.
- Quantification results include uncertainty and normalisation details.
- Discovery and validation evidence are separated.
- Tool and dataset assumptions are confirmed with the user.
- The boundary statement is included.
