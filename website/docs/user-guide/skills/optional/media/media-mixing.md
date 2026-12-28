---
title: "Mixing — Mix a multitrack session — balance, EQ, dynamics, space and automation to a clear mix"
sidebar_label: "Mixing"
description: "Mix a multitrack session — balance, EQ, dynamics, space and automation to a clear mix"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Mixing

Mix a multitrack session — balance, EQ, dynamics, space and automation to a clear mix.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/mixing` |
| Path | `optional-skills/media/mixing` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `audio`, `mixing`, `balance`, `eq`, `dynamics` |
| Related skills | [`audio-engineering`](/docs/user-guide/skills/optional/media/media-audio-engineering), [`mastering`](/docs/user-guide/skills/optional/media/media-mastering), [`music-production`](/docs/user-guide/skills/optional/media/media-music-production), [`sound-design`](/docs/user-guide/skills/bundled/media/media-sound-design) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Mixing

A digital audio workstation (Pro Tools, Logic Pro, Ableton Live, Reaper, Studio One or similar) and its plugins must be installed by the user; the agent cannot verify that a desktop application or plugin is installed — confirm with the user before giving application-specific steps.

## When to Use
- Balancing a multitrack session into a finished stereo mix.
- Diagnosing a mix that is muddy, harsh, cluttered or lifeless.
- Preparing a mix for mastering and delivery.

Not for: recording or session setup (use `audio-engineering`) or final loudness and delivery (use `mastering`).

## Procedure
1. Confirm the track list, reference tracks, target format and where the mix will be heard.
2. Organise the session: naming, colour coding, groups and busses.
3. Set the static balance first with faders only, then check gain staging and headroom.
4. Carve EQ and dynamics: remove masking, control resonances and compress where it helps.
5. Add space and depth: reverb, delay and stereo placement, keeping the centre for the lead.
6. Use automation to shape the arrangement and transitions; check the mix at low volume and on a phone speaker.
7. Print the mix with headroom for mastering and keep a note of the processing chain.

## Pitfalls
- Fixing balance problems with EQ when faders would do.
- Over-compressing every track until the mix loses dynamics.
- Mixing loud only; check at low level and on small speakers.
- Assuming plugins the user may not own; confirm before naming a specific chain.

## Verification
- The static balance was set before processing was added.
- The mix peaks below the agreed headroom and translates on more than one playback system.
- Reference comparison and processing chain are recorded.
