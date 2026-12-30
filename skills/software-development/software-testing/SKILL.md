---
name: software-testing
description: "Test software — test strategy, levels, test cases, automation and defect reporting."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, testing, quality, test-cases, automation]
    related_skills: [quality-assurance, test-driven-development, systematic-debugging, performance-optimization, application-security]
    category: software-development
---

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
