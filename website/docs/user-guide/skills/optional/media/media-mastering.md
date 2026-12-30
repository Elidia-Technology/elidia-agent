---
title: "Mastering — Master finished mixes — loudness, dynamics, tone, sequencing and delivery specs"
sidebar_label: "Mastering"
description: "Master finished mixes — loudness, dynamics, tone, sequencing and delivery specs"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Mastering

Master finished mixes — loudness, dynamics, tone, sequencing and delivery specs.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/mastering` |
| Path | `optional-skills/media/mastering` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `audio`, `mastering`, `loudness`, `delivery` |
| Related skills | [`mixing`](/docs/user-guide/skills/optional/media/media-mixing), [`audio-engineering`](/docs/user-guide/skills/optional/media/media-audio-engineering), [`music-production`](/docs/user-guide/skills/optional/media/media-music-production) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Mastering

The `ffmpeg` command-line tool must be installed and on PATH for loudness measurement and verification (the skill declares it as a prerequisite and the skill catalogue checks it). A standalone mastering application or DAW (iZotope Ozone, Steinberg WaveLab, Pro Tools, Logic Pro or similar) must be installed by the user for interactive work; the agent cannot verify that a desktop application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Turning a finished mix into a release master.
- Meeting a streaming, broadcast or physical delivery loudness target.
- Checking and correcting a master's true peak and tonal balance.

Not for: balancing a multitrack mix (use `mixing`) or repairing damaged recordings (use `audio-restoration`).

## Procedure
1. Confirm the target: platform or label loudness and true-peak spec, sample rate, bit depth and codec.
2. Check the mix has headroom and is free of clipping before any processing.
3. Apply gentle tonal correction, then control dynamics and stereo width; fix problems in the mix where possible.
4. Sequence and space tracks if an album; check transitions and relative levels.
5. Measure integrated loudness and true peak — for example `ffmpeg -i master.wav -af ebur128=peak=true -f null -`.
6. If the master needs only a loudness match, `loudnorm` can normalise it; confirm the result is not crushed.
7. Export the delivery master (for example WAV or DDP), then measure the encoded file too, because lossy encoding can raise peaks.

## Pitfalls
- Pushing loudness until the dynamics are crushed; target the spec, not the loudest file.
- Clipping true peak after lossy encoding; measure the encoded output.
- Mastering a mix that still has balance or level problems.
- Assuming a standalone mastering application is installed; confirm with the user.

## Verification
- Measured integrated loudness and true peak from `ffmpeg ebur128` meet the stated spec.
- The exported master and its lossy version are both measured.
- Sample rate, bit depth and format match the delivery spec.
