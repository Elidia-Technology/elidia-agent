---
name: firmware-development
description: "Firmware development — C/C++/Rust, HAL, build systems, debugging, bootloaders, OTA and on-target tests."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, firmware, embedded, c, rust, bootloader, ota]
    related_skills: [embedded-systems, microcontroller-programming, hardware-testing, iot-development]
    category: engineering
    requires_toolsets: [terminal]
---

# Firmware Development

Firmware development writes and verifies the code that runs on a device: drivers, control logic, communication stacks, bootloader and update path. The work is to build reproducibly, debug on real hardware, and prove behaviour on target rather than only on a host.

Cross-compilers, SDKs, debug probes (SWD/JTAG) and build systems (CMake, PlatformIO, cargo) must be installed by the user; the agent cannot verify which toolchain or target is present — confirm with the user before giving tool-specific commands.

## When to Use
- Writing or refactoring firmware for a microcontroller or embedded target.
- Setting up a build, flashing and debugging workflow for a target board.
- Implementing a bootloader, OTA update or recovery path.
- Debugging a hard fault, hang, timing problem or memory issue on target.

Not for: architecture and partitioning (use `embedded-systems`), peripheral-level programming (use `microcontroller-programming`), or network protocols (use `iot-development`).

## Procedure
1. Confirm the target, toolchain version, build system and debug probe; record them.
2. Make the build reproducible: pinned toolchain, dependency lock, warning flags and a clean build command.
3. Structure the code: portable core logic separated from HAL calls, clear module boundaries and error returns.
4. Implement drivers and services against the vendor HAL or CMSIS, checking every register access against the reference manual.
5. Debug on target with SWD/JTAG: breakpoints, trace, fault handlers that log the cause, and semihosting where available.
6. Test: unit tests on host for portable logic, on-target tests for drivers, and HIL tests for timing and interfaces.
7. Design the update path: signed or verified images, atomic switch, rollback and a recovery mode.
8. Measure: stack and heap usage, worst-case timing, flash and RAM budget, and power in each mode.

## Pitfalls
- Developing only on a host simulator and never running on the target board.
- Hard-coded addresses, clocks or register values copied from an example for a different part.
- Ignoring compiler warnings or undefined behaviour that only appears at optimisation level.
- A bootloader that cannot recover from a failed update.
- Unbounded recursion or large stack buffers on small-RAM parts.
- No fault handler logging, so a crash leaves no evidence.

## Verification
- Target, toolchain and debug probe are recorded and the build reproduces from a clean checkout.
- On-target tests or HIL runs pass for drivers and timing.
- Flash, RAM and stack usage are measured against the target's limits.
- Boot, update, rollback and recovery paths are tested, including a power cut during update.
- Fault handlers produce a logged cause for every observed crash.
