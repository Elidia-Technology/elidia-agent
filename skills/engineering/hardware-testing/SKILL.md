---
name: hardware-testing
description: "Hardware testing — test plans, bring-up, instrumentation, environmental, EMC and reliability verification."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, testing, verification, instrumentation, emc, reliability]
    related_skills: [hardware-prototyping, electronic-simulation, digital-electronics, quality-assurance]
    category: engineering
---

# Hardware Testing

Hardware testing proves that a physical product meets its requirements across voltage, temperature, load and time. The work is to write a test plan from the requirements, measure with the right instruments and pass limits, and record evidence that survives review and regulatory scrutiny.

Knowledge-only: no software is required.

## When to Use
- Writing a test plan for a board, module or finished product.
- Planning bench bring-up and functional verification.
- Designing environmental, EMC, reliability or lifetime testing.
- Diagnosing a failure and proving a fix with measurements.

Not for: prototyping and first bring-up steps (use `hardware-prototyping`), simulation of circuits (use `electronic-simulation`), or software quality assurance (use `quality-assurance`).

## Procedure
1. Derive test cases from every requirement: function, performance, interface, safety, environment and lifetime.
2. Define for each test the setup, instrument, measurement point, pass limit and sample size.
3. Build the bench: power supplies with current limits, DMM, oscilloscope, logic analyser, signal source and load.
4. Run functional and performance tests at nominal conditions first, then at corner conditions (supply, temperature, load).
5. Run environmental tests where required: thermal cycling, vibration, humidity, ingress and drop.
6. Plan EMC pre-compliance: emissions and immunity, with the test house's standards and limits named.
7. Run reliability and lifetime tests: burn-in, accelerated life and failure analysis of any failures.
8. Record raw measurements and trace every result to a requirement, then report pass, fail and open items.

## Pitfalls
- Testing only at room temperature and nominal supply, missing corner failures.
- A pass limit that is not traceable to a requirement.
- Measuring with the wrong bandwidth, probe or grounding, producing false results.
- No sample size or statistical basis for reliability claims.
- Skipping EMC until the certification lab, when fixes are expensive.
- Reporting a failure without preserving the evidence and the failing unit.

## Verification
- Every requirement has a test case with setup, limit and sample size.
- Corner-condition and environmental results are recorded, not only nominal.
- Failures are investigated to root cause with evidence retained.
- EMC and safety results name the standard and the test house.
- The final report separates passed, failed and untested items with raw data attached.
