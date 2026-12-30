---
title: "Music Production — Produce a track — DAW session setup, tracking, editing, sound selection and release prep"
sidebar_label: "Music Production"
description: "Produce a track — DAW session setup, tracking, editing, sound selection and release prep"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Music Production

Produce a track — DAW session setup, tracking, editing, sound selection and release prep.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/music-production` |
| Path | `optional-skills/media/music-production` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `music`, `production`, `daw`, `recording` |
| Related skills | [`mixing`](/docs/user-guide/skills/optional/media/media-mixing), [`mastering`](/docs/user-guide/skills/optional/media/media-mastering), [`music-arrangement`](/docs/user-guide/skills/bundled/media/media-music-arrangement), [`music-composition`](/docs/user-guide/skills/bundled/media/media-music-composition) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Music Production

A digital audio workstation (Ableton Live, Logic Pro, FL Studio, Pro Tools, Reaper or similar) and its plugins must be installed by the user for interactive work; the agent cannot verify that a desktop application or plugin is installed — confirm with the user before giving application-specific steps.

## When to Use
- Setting up a production session for a song or beat.
- Tracking, comping and editing performances in a DAW.
- Preparing stems and release files from a finished session.

Not for: mixing decisions (use `mixing`) or final loudness and delivery (use `mastering`).

## Procedure
1. Confirm the project format, tempo, key, sample rate and bit depth, and the DAW the user has.
2. Set up the session: tempo grid, count-in, headroom, track naming and a saved backup.
3. Track or program parts: record with clean gain staging, keep takes organised and comp the best performances.
4. Edit: tighten timing, remove noise and fix obvious errors non-destructively.
5. Select and shape sounds: instruments, samples and automation that serve the arrangement.
6. Export stems and a reference mix with consistent naming; keep the session file and all media.
7. List what must be checked in the user's DAW — the agent cannot open it.

## Pitfalls
- Recording too hot and clipping, or leaving no headroom for mixing.
- Making destructive edits that remove the ability to revise a take.
- Assuming a DAW or plugin the user may not own; confirm before application-specific steps.

## Verification
- Session format, sample rate and bit depth match the stated project spec.
- Stems are exported with consistent names and sum back to the reference mix.
- The DAW and plugin availability has been confirmed with the user.
