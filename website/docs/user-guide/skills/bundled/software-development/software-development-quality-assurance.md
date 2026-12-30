---
title: "Quality Assurance — Assure software quality — standards, review, risk-based checks and release readiness"
sidebar_label: "Quality Assurance"
description: "Assure software quality — standards, review, risk-based checks and release readiness"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Quality Assurance

Assure software quality — standards, review, risk-based checks and release readiness.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/quality-assurance` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `quality`, `qa`, `review`, `release` |
| Related skills | [`software-testing`](/docs/user-guide/skills/bundled/software-development/software-development-software-testing), [`application-security`](/docs/user-guide/skills/optional/software-development/software-development-application-security), [`performance-optimization`](/docs/user-guide/skills/optional/software-development/software-development-performance-optimization), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture), [`code-wiki`](/docs/user-guide/skills/optional/software-development/software-development-code-wiki) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Quality Assurance

Quality assurance builds the checks and processes that make software quality visible and repeatable: standards, reviews, risk-based verification and a clear release gate. It complements testing by covering the whole delivery process, not just the code under test.

Knowledge-only: no software is required.

## When to Use
- Defining or improving the quality process for a team or release.
- Deciding what must be verified before a release.
- Reviewing whether a change meets the quality bar.
- Investigating recurring defects and process gaps.
- Preparing a release checklist.

Not for: writing and running test cases (use `software-testing`), performance testing (use `performance-optimization`), or security assessment (use `application-security`).

## Procedure
1. Agree on the quality standards: coding conventions, review requirements, test expectations and definition of done.
2. Identify risks by impact and likelihood, and focus checks where failure matters most.
3. Define the gates: what evidence is required at review, merge and release.
4. Review changes against the standards, separating correctness issues from style preferences.
5. Track defects by root cause and look for patterns rather than fixing each in isolation.
6. Verify release readiness: tests pass, migrations are reversible, rollback exists and monitoring is in place.
7. Record the evidence and the decision; incomplete evidence is not a pass.

## Pitfalls
- Treating a checklist as a formality without evidence.
- Passing a release on "looks good" rather than observed results.
- Reviewing style and missing correctness or security issues.
- Fixing symptoms without addressing recurring root causes.
- Requirements changing without the test expectations changing.
- Marking work done while evidence is missing.
- Blaming individuals for systemic defects.

## Verification
- Standards and definition of done are written and applied.
- Each gate lists the evidence required.
- Reviews separate correctness from preference.
- Release decisions cite observed evidence.
- Defect trends are reviewed, not just individual defects.
- The release gate is applied consistently.
