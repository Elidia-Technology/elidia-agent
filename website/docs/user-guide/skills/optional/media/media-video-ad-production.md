---
title: "Video Ad Production — Produce a video ad end to end — pre-production, shoot, edit, sound, graphics and delivery"
sidebar_label: "Video Ad Production"
description: "Produce a video ad end to end — pre-production, shoot, edit, sound, graphics and delivery"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Video Ad Production

Produce a video ad end to end — pre-production, shoot, edit, sound, graphics and delivery.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/video-ad-production` |
| Path | `optional-skills/media/video-ad-production` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `advertising`, `video`, `production`, `editing` |
| Related skills | [`commercial-scriptwriting`](/docs/user-guide/skills/bundled/media/media-commercial-scriptwriting), [`ad-storyboarding`](/docs/user-guide/skills/bundled/media/media-ad-storyboarding), [`promo-video-production`](/docs/user-guide/skills/optional/media/media-promo-video-production), [`film-editing`](/docs/user-guide/skills/optional/media/media-film-editing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Video Ad Production

The `ffmpeg` command-line tool must be installed and on PATH for the CLI steps (the skill declares it as a prerequisite and the skill catalogue checks it). A desktop editing or design application (DaVinci Resolve, Adobe Premiere Pro, Final Cut Pro, Adobe After Effects or similar) must be installed by the user for interactive work; the agent cannot verify that a GUI application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Producing a video ad from script to final delivery.
- Managing production of multiple channel versions.
- Preparing final exports with the right specs.

Not for: writing the script (use `commercial-scriptwriting`) or boards (use `ad-storyboarding`).

## Procedure
1. Confirm the brief: duration, aspect ratios (16:9, 9:16, 1:1), channels, mandatory elements and deadline.
2. Pre-production: script, board, shot list, cast, locations and schedule.
3. Shoot or source assets: log takes and check audio, framing and continuity against the board.
4. Edit: assemble to the script, cut for pace, add music and sound design and temp graphics.
5. Review and approve: collect notes, produce a revision list and lock picture.
6. Finish: colour, audio mix to loudness spec, graphics and legal line; export per channel.
7. Verify each export's format, duration, resolution, audio levels and file naming.

## Pitfalls
- Shooting only 16:9 and losing the 9:16 crop.
- Missing legal text or the end card in a version.
- Audio levels outside platform specs.

## Verification
- Every version matches its channel spec (ratio, duration, codec, loudness).
- Mandatory elements appear in each version.
- The revision list is closed or remaining notes are listed.
