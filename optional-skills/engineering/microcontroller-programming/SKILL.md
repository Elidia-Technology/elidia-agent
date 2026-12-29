---
name: microcontroller-programming
description: "Microcontroller programming — GPIO, timers, ADC, DMA, interrupts, RTOS and vendor SDKs."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [engineering, microcontroller, mcu, gpio, dma, interrupt, rtos]
    related_skills: [embedded-systems, firmware-development, sensor-integration, iot-development]
    category: engineering
    requires_toolsets: [terminal]
---

# Microcontroller Programming

Microcontroller programming configures the on-chip peripherals — GPIO, timers, ADC, DAC, DMA, UART/SPI/I2C and interrupts — and builds the scheduling around them. The work is to configure each peripheral correctly from the reference manual and prove timing and data flow on the target.

The vendor SDK or toolchain (for example STM32Cube, ESP-IDF, Zephyr or a bare-metal CMSIS setup) and a debug probe must be installed by the user; the agent cannot verify which MCU family or SDK is present — confirm with the user before giving register- or API-specific steps.

## When to Use
- Configuring GPIO, timers, PWM, ADC, DMA or communication peripherals on an MCU.
- Choosing between polling, interrupts, DMA or an RTOS task for a job.
- Implementing or debugging an interrupt-driven driver.
- Bringing up a new MCU family or porting code between families.

Not for: system architecture (use `embedded-systems`), full firmware build and update strategy (use `firmware-development`), or analog signal conditioning (use `analog-electronics`).

## Procedure
1. Confirm the MCU part number, package, clock tree and the SDK or HAL version in use.
2. Read the reference manual section for each peripheral before writing configuration: clock enable, pin mux, mode and timing.
3. Configure clock tree and power first, then verify with a scope or by toggling a pin.
4. Configure each peripheral with explicit, checked values; do not copy example values from another part.
5. Choose the data path: polling for simple, interrupt for events, DMA for high-rate transfers; document the choice.
6. Set interrupt priorities with a defined rule, keep handlers short and defer work to a task or flag.
7. Use an RTOS (FreeRTOS, Zephyr) when tasks and priorities justify it; size stacks and use priority inheritance for shared locks.
8. Verify on target: measure timing, check data integrity under load, and exercise error paths.

## Pitfalls
- Copying register or HAL values from an example for a different part or clock configuration.
- Forgetting to enable the peripheral clock or the pin alternate function.
- Long interrupt handlers or priority inversions that break real-time behaviour.
- DMA buffer overwritten before it is consumed, or cache coherency on parts with a cache.
- Polling loops that block other tasks.
- No error handling for bus faults, overrun or timeout.

## Verification
- Clock tree and peripheral configuration are documented against the reference manual.
- Each peripheral is verified on target with measured timing or data.
- Interrupt latency and handler duration are measured and within budget.
- DMA and buffer lifetimes are checked under load.
- Error paths (overrun, timeout, bus fault) are tested.
