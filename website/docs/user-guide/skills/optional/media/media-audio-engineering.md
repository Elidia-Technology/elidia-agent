---
title: "Audio Engineering — Record and process audio — signal flow, gain staging, editing, routing and delivery"
sidebar_label: "Audio Engineering"
description: "Record and process audio — signal flow, gain staging, editing, routing and delivery"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Audio Engineering

Record and process audio — signal flow, gain staging, editing, routing and delivery.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/audio-engineering` |
| Path | `optional-skills/media/audio-engineering` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `audio`, `engineering`, `recording`, `signal` |
| Related skills | [`mixing`](/docs/user-guide/skills/optional/media/media-mixing), [`mastering`](/docs/user-guide/skills/optional/media/media-mastering), [`audio-restoration`](/docs/user-guide/skills/optional/media/media-audio-restoration), [`sound-design`](/docs/user-guide/skills/bundled/media/media-sound-design) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Audio Engineering

A digital audio workstation and audio interface must be installed or connected by the user; the agent cannot verify that a desktop application or hardware device is present — confirm with the user before giving application-specific steps.

## When to Use
- Planning or diagnosing a recording session's signal flow.
- Fixing gain staging, routing or level problems.
- Preparing audio files for editing, mixing or delivery.

Not for: the creative balance of a mix (use `mixing`) or repair of damaged audio (use `audio-restoration`).

## Procedure
1. Confirm the source, destination, sample rate, bit depth and channel layout.
2. Draw the signal flow from source to storage: microphone or line in, preamp, interface, DAW track and output.
3. Set gain staging so the signal peaks with headroom and noise floor stays low.
4. Choose microphones, placement and polar patterns where recording; note what must be tested.
5. Edit and route: naming, track organisation, bussing, reference levels and monitoring.
6. Check for phase, hum, clipping and clock/sample-rate mismatches.
7. Define delivery specs and verification steps; mark anything that needs the user's hardware or ears.

## Pitfalls
- Recording with excessive gain and clipping the converter.
- Mismatched sample rates or clock settings between devices.
- Assuming a specific interface or DAW; confirm the user's setup first.

## Verification
- Signal flow is written from source to output with levels at each stage.
- Sample rate, bit depth and channel layout match the delivery spec.
- Hardware and application assumptions are confirmed with the user.
