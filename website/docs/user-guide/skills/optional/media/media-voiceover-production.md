---
title: "Voiceover Production — Produce voiceover — script prep, performance direction, recording, editing and delivery"
sidebar_label: "Voiceover Production"
description: "Produce voiceover — script prep, performance direction, recording, editing and delivery"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Voiceover Production

Produce voiceover — script prep, performance direction, recording, editing and delivery.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/voiceover-production` |
| Path | `optional-skills/media/voiceover-production` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `voiceover`, `audio`, `production`, `narration`, `recording` |
| Related skills | [`podcast-production`](/docs/user-guide/skills/optional/media/media-podcast-production), [`audio-engineering`](/docs/user-guide/skills/optional/media/media-audio-engineering), [`mixing`](/docs/user-guide/skills/optional/media/media-mixing), [`audio-restoration`](/docs/user-guide/skills/optional/media/media-audio-restoration) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Voiceover Production

The `ffmpeg` command-line tool must be installed and on PATH for trimming, loudness processing and export (the skill declares it as a prerequisite and the skill catalogue checks it). Recording software or a DAW (Audacity, Adobe Audition, Logic Pro, Reaper or similar) must be installed by the user for interactive work; the agent cannot verify that a desktop application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Preparing a script for narration or an advert voiceover.
- Directing a performer's pace, tone and emphasis.
- Editing, levelling and delivering a finished voiceover.

Not for: producing a full podcast episode (use `podcast-production`) or composing music (use `music-composition`).

## Procedure
1. Confirm the script, runtime, intended tone, audience and delivery format.
2. Prepare the script: mark breaths, pauses, emphasis and pronunciation for difficult words.
3. Direct the performance: give notes on pace, energy, emphasis and character, and offer an alternative read.
4. Record with clean gain staging, a quiet room and a consistent microphone distance.
5. Edit in `ffmpeg` or the user's editor: remove flubs, clicks and long breaths, keep the natural rhythm.
6. Process lightly: high-pass rumble, gentle de-noise if needed, balance and set the loudness target.
7. Deliver in the requested format and loudness; verify duration, sample rate and levels.

## Pitfalls
- Editing out every breath and pause until the read sounds robotic.
- Heavy noise reduction or compression that dulls the voice.
- Delivering the wrong loudness or format for the platform.
- Assuming a recording application is installed; confirm with the user.

## Verification
- Edited duration matches the script and target runtime.
- Measured loudness and true peak from `ffmpeg ebur128` meet the delivery spec.
- Export format, sample rate and bit depth match the brief.
