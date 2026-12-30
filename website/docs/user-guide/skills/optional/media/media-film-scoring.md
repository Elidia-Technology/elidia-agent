---
title: "Film Scoring — Score to picture — spotting, cue writing, sync, orchestration and recording delivery"
sidebar_label: "Film Scoring"
description: "Score to picture — spotting, cue writing, sync, orchestration and recording delivery"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Film Scoring

Score to picture — spotting, cue writing, sync, orchestration and recording delivery.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/film-scoring` |
| Path | `optional-skills/media/film-scoring` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `film`, `score`, `music`, `sync`, `composition` |
| Related skills | [`background-score-composition`](/docs/user-guide/skills/bundled/media/media-background-score-composition), [`film-direction`](/docs/user-guide/skills/bundled/media/media-film-direction), [`film-editing`](/docs/user-guide/skills/optional/media/media-film-editing), [`music-arrangement`](/docs/user-guide/skills/bundled/media/media-music-arrangement) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Film Scoring

The `ffmpeg` command-line tool must be installed and on PATH for probing picture timing and rendering temp mixes (the skill declares it as a prerequisite and the skill catalogue checks it). A DAW or notation application (Logic Pro, Cubase, Digital Performer, Dorico or similar) must be installed by the user for interactive work; the agent cannot verify that a desktop application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Taking a spotted scene list and writing cues to picture.
- Planning tempo, click and hit points for a cue.
- Preparing score delivery — stems, cue sheet and session files.

Not for: deciding where music should go without picture (use `background-score-composition`) or mixing the final soundtrack (use `mixing`).

## Procedure
1. Confirm picture lock, frame rate and timecode from the supplied files — for example `ffprobe -v error -show_entries format=duration:stream=codec_type,r_frame_rate,start_time`.
2. Build a spotting map: cue start and end, hit points and the moments that stay silent.
3. Set tempo and meter per cue so bar lines land on the hit points; write the click or tempo map.
4. Compose the cue material — themes, harmony, orchestration — using `music-composition` and `music-arrangement` for craft.
5. Produce a mock-up or temp mix; render it with `ffmpeg` and check sync against the picture.
6. Prepare recording materials: full score, parts, click and conductor cues.
7. Deliver cue sheet, stems and session files; state what depends on picture or recording.

## Pitfalls
- Writing to a cut that is not locked; confirm picture lock first.
- Missing a hit point because the tempo map was set after composing.
- Delivering a cue with no cue-sheet metadata or stem naming.
- Assuming a DAW or notation app the user may not own; confirm first.

## Verification
- Every cue has timecoded start/end and hit points.
- Rendered temp mixes are checked against the picture for sync.
- Cue sheet, stems and session files are listed in the delivery notes.
