---
title: "Software Testing — Test software — test strategy, levels, test cases, automation and defect reporting"
sidebar_label: "Software Testing"
description: "Test software — test strategy, levels, test cases, automation and defect reporting"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Software Testing

Test software — test strategy, levels, test cases, automation and defect reporting.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/software-testing` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `testing`, `quality`, `test-cases`, `automation` |
| Related skills | [`quality-assurance`](/docs/user-guide/skills/bundled/software-development/software-development-quality-assurance), [`test-driven-development`](/docs/user-guide/skills/bundled/software-development/software-development-test-driven-development), [`systematic-debugging`](/docs/user-guide/skills/bundled/software-development/software-development-systematic-debugging), [`performance-optimization`](/docs/user-guide/skills/optional/software-development/software-development-performance-optimization), [`application-security`](/docs/user-guide/skills/optional/software-development/software-development-application-security) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Software Testing

Software testing establishes evidence that software behaves as required. It covers test strategy, the levels of testing, how to write and run test cases, and how to report what was found. Good testing is risk-based and produces evidence, not confidence.

Knowledge-only: no software is required.

## When to Use
- Planning testing for a feature, change or release.
- Writing test cases and test data.
- Choosing between unit, integration and end-to-end tests.
- Reporting defects with reproduction steps.
- Reviewing a test suite for gaps.

Not for: process-level quality management (use `quality-assurance`), performance load testing (use `performance-optimization`), or debugging a failure (use `systematic-debugging`).

## Procedure
1. Start from the requirements and risks: what must be true, and where failure would hurt most.
2. Define the test levels: unit for logic, integration for boundaries, end-to-end for user journeys, and non-functional where relevant.
3. Write test cases with preconditions, steps, inputs and expected results, including boundary and invalid inputs.
4. Choose representative and adversarial test data; do not only test the happy path.
5. Automate repeatable checks; keep tests deterministic and independent of each other.
6. Run the suite and record actual results, including failures.
7. Report each defect with environment, steps, expected and actual, and severity.
8. Track coverage by requirement, not just by line count.

## Pitfalls
- Testing only the happy path.
- Tests that depend on execution order or shared state.
- Assertions weakened to make a test pass.
- Mocking the very integration under test.
- No test for authorisation or failure handling.
- Reporting pass without running the tests.
- Treating a green suite as proof the requirement is met.

## Verification
- Each requirement has at least one test case.
- Boundary and invalid inputs are covered.
- Tests are deterministic and independent.
- Results are recorded from actual runs.
- Defects include reproduction steps and expected versus actual.
- Coverage is mapped back to requirements.
