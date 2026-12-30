---
name: electronic-circuit-design
description: "Electronic circuit design — requirements, architecture, component selection, schematic review and validation plan."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, electronics, circuit-design, hardware, design]
    related_skills: [schematic-design, digital-electronics, analog-electronics, pcb-design]
    category: engineering
---

# Electronic Circuit Design

Electronic circuit design turns a functional requirement into a working, manufacturable circuit: power, signal path, interfaces, protection and testability. The work is deciding the architecture and the components that meet the requirement with margin, and proving the design on the bench before layout or production.

Knowledge-only: no software is required.

## When to Use
- Turning a product or subsystem requirement into a circuit architecture.
- Selecting components and drawing the block-level design for a board.
- Reviewing a design before schematic capture or layout starts.
- Planning bench validation and test points for a new circuit.

Not for: drawing the schematic sheets (use `schematic-design`), board layout (use `pcb-design`), or choosing logic families and timing (use `digital-electronics`).

## Procedure
1. Write the requirement as measurable limits: supply range, current, load, accuracy, bandwidth, temperature, size and cost.
2. Draw the block diagram: power tree, signal chain, digital core, interfaces, protection and ground strategy. Mark every rail and every interface.
3. Size the power tree: regulator topology per rail, dropout and headroom, thermal budget, inrush and sequencing.
4. Choose components against the requirement, not a favourite part: check voltage/current/derating, tolerance, package availability and lifecycle.
5. Define each signal path: impedance, drive strength, termination, filtering and level shifting.
6. Add protection and robustness: ESD, reverse polarity, over-voltage, over-current, decoupling and watchdog.
7. Plan testability: test points on every rail and critical node, debug headers, and a bring-up order.
8. Review the design against the requirement line by line, and record every open risk with the test that will close it.

## Pitfalls
- Starting with a schematic before the power tree and interface list are fixed.
- Choosing parts from a datasheet headline without derating and tolerance analysis.
- Forgetting decoupling, return paths or ground strategy until layout.
- No test points or debug access, making bring-up guesswork.
- Assuming a vendor's reference design meets this requirement without checking its assumptions.
- Skipping the review, so a single missing pull-up or level shift reaches the board.

## Verification
- Every requirement in the brief maps to a circuit block and a measurable check.
- Power tree lists each rail, its source, load, margin and sequencing.
- Every chosen part has voltage/current/temperature derating and lifecycle status recorded.
- Protection and testability are present in the design, not deferred to layout.
- The validation plan names the instrument, the measurement and the pass limit for each block.
