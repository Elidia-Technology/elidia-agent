---
name: digital-electronics
description: "Digital electronics — logic families, timing, state machines, clocking, metastability and verification."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, digital, logic, timing, state-machine, verification]
    related_skills: [analog-electronics, fpga-research, schematic-design, electronic-circuit-design]
    category: engineering
---

# Digital Electronics

Digital electronics design combines logic gates, flip-flops and memories into circuits that compute and communicate correctly at a target clock rate. The work is to choose logic families and timing budgets, handle clock-domain crossings and reset, and verify the design before and after it is built.

Knowledge-only: no software is required.

## When to Use
- Designing combinational and sequential logic for a board or subsystem.
- Calculating timing budgets across logic paths and interfaces.
- Designing state machines, counters and handshake protocols.
- Reviewing clocking, reset, metastability and verification for a digital design.

Not for: analog front ends (use `analog-electronics`), FPGA implementation and synthesis (use `fpga-research`), or circuit architecture (use `electronic-circuit-design`).

## Procedure
1. Write the function as a truth table, state table or protocol description before choosing parts.
2. Choose the logic family by voltage, speed, power and drive requirements; check fan-out and level compatibility.
3. Partition into combinational logic, registers and state machines; separate control and datapath.
4. Define the clock architecture: sources, division, enable and reset, and every clock-domain crossing.
5. Calculate timing: setup and hold, clock-to-out, propagation delay and interface budgets, including margin for temperature and voltage.
6. Handle metastability with synchronisers, handshakes or FIFOs for every asynchronous input and clock crossing.
7. Design reset and power-on behaviour: defined state, reset synchronisation and safe defaults.
8. Verify: simulate the logic and timing where tools allow, then check on hardware with a logic analyser.

## Pitfalls
- Ignoring setup and hold margins or relying on typical rather than worst-case delays.
- Unsynchronised asynchronous inputs causing metastability.
- Multiple clocks with no defined relationship and no crossing strategy.
- Reset that does not reach every register, or releases asynchronously.
- Fan-out or level mismatch between logic families.
- No power-on safe state, so outputs glitch during start-up.

## Verification
- Truth table, state table and timing budget are documented.
- Every asynchronous input and clock crossing has a defined synchroniser or protocol.
- Timing analysis uses worst-case data and shows positive margin.
- Simulation or bench measurement confirms the logic function and timing.
- Reset, power-on and fault states are defined and tested.
