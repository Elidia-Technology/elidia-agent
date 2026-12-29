---
name: clinical-trial-research
description: "Research clinical trials — registry search, design, endpoints and results."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [medical, clinical-trials, research, registry, evidence]
    related_skills: [clinical-research-analysis, medical-literature-systematic-review, aiutils-medical-research]
    category: medical
    requires_toolsets: [terminal]
---

# Clinical Trial Research

The boundary, first: this skill provides evidence-based research and decision support only — not a diagnosis, not prescribing, and not a substitute for a licensed clinician. Cite peer-reviewed or authoritative sources, distinguish established findings from hypotheses, never claim a cure without validated evidence, and protect sensitive health information.

Trial registries and databases (ClinicalTrials.gov, WHO ICTRP, EU CTR) must be accessible to the user; Elidia's `research_sources` pack can query ClinicalTrials.gov for registered studies with status and phase, but the agent cannot verify that other registries, API keys or full-text access are configured or that coverage is complete — confirm with the user before giving registry-specific steps.

## When to Use
- Searching registered trials for a condition, drug or intervention.
- Summarising trial design, endpoints, status and results.
- Mapping the trial landscape before a research decision.

Not for: appraising study quality and bias (use `clinical-research-analysis`), a full systematic review (use `medical-literature-systematic-review`), or general literature summaries (use `aiutils-medical-research`).

## Procedure
1. Define the condition, intervention, population and phase or status filters.
2. Search the relevant registries and record NCT or registry identifiers.
3. Extract sponsor, design, arms, endpoints, enrolment, status and dates.
4. Note where results are posted, published or missing.
5. Distinguish completed from terminated, withdrawn or ongoing studies.
6. Summarise the landscape and gaps; separate registered plans from reported results.
7. Flag that registry entries are self-reported and need verification.

## Pitfalls
- Treating a registered trial as evidence of efficacy.
- Ignoring terminated, withdrawn or unpublished studies.
- Comparing phases or endpoints without noting their differences.
- Assuming one registry covers all trials globally.
- Citing an identifier or status without verifying it.

## Verification
- Every trial cites its registry identifier, status and date.
- Design, endpoints and enrolment are recorded from the registry entry.
- Registered plans and reported results are separated.
- Registry coverage limits are stated.
- The boundary statement is included.
