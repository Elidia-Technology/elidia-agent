---
name: hardware-prototyping
description: "Hardware prototyping — breadboard to board, power, bring-up, enclosure and DFM handoff."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, prototyping, hardware, bring-up, enclosure, dfm]
    related_skills: [pcb-design, hardware-testing, 3d-printing-design, design-for-manufacturing]
    category: engineering
---

# Hardware Prototyping

Hardware prototyping turns a design into something real enough to test: breadboard or perfboard first, then a custom board, then a mechanical enclosure and a manufacturable revision. The work is to iterate quickly without losing the evidence that each revision worked.

Knowledge-only: no software is required.

## When to Use
- Building a first bench prototype from a circuit design.
- Deciding when to move from breadboard to a custom PCB.
- Bringing up a new board safely for the first time.
- Planning enclosure, connectors and a manufacturable revision.

Not for: laying out a production board (use `pcb-design`), designing the circuit architecture (use `electronic-circuit-design`), or formal test planning (use `hardware-testing`).

## Procedure
1. Write the prototype goal: which questions it must answer and which functions it must prove.
2. Build on breadboard or perfboard for logic and low-speed circuits; go to a PCB when speed, noise, power or connectors demand it.
3. Keep the first prototype close to the final schematic, with test points and debug headers exposed.
4. Bring up in stages: verify supplies unloaded, check current limits, then power sections in sequence.
5. Check each block with the right instrument before connecting the next: rails, clocks, reset, communication.
6. Document every deviation from the design and every fix made during bring-up.
7. Design the enclosure and connectors for assembly and service access, with the board fixed by defined mounts.
8. Record what must change for the next revision and hand it to design-for-manufacturing review.

## Pitfalls
- Powering everything at once on first bring-up and damaging the board.
- Breadboard parasitics hiding a timing or noise problem that only appears on a board.
- No test points or headers, so debugging requires probing tiny pads.
- Building the enclosure before the board layout and connectors are fixed.
- Losing track of which revision has which fix.
- Skipping current limiting and fuse protection on a new board.

## Verification
- Prototype goals are written and each is tested.
- Bring-up followed a staged order with current-limited supplies.
- Deviations and fixes are recorded against the design revision.
- The next-revision change list exists and is reviewed.
- Enclosure, mounts and connectors are checked for fit and service access.
