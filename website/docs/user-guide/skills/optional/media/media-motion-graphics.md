---
title: "Motion Graphics — Create motion graphics — kinetic type, logos, lower thirds, data and transitions — for video"
sidebar_label: "Motion Graphics"
description: "Create motion graphics — kinetic type, logos, lower thirds, data and transitions — for video"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Motion Graphics

Create motion graphics — kinetic type, logos, lower thirds, data and transitions — for video.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/media/motion-graphics` |
| Path | `optional-skills/media/motion-graphics` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `motion-graphics`, `video`, `animation`, `advertising` |
| Related skills | [`video-ad-production`](/docs/user-guide/skills/optional/media/media-video-ad-production), [`promo-video-production`](/docs/user-guide/skills/optional/media/media-promo-video-production), [`3d-animation`](/docs/user-guide/skills/optional/media/media-3d-animation), [`ad-storyboarding`](/docs/user-guide/skills/bundled/media/media-ad-storyboarding) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Motion Graphics

The `ffmpeg` command-line tool must be installed and on PATH for the CLI steps (the skill declares it as a prerequisite and the skill catalogue checks it). A desktop editing or design application (DaVinci Resolve, Adobe Premiere Pro, Final Cut Pro, Adobe After Effects or similar) must be installed by the user for interactive work; the agent cannot verify that a GUI application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Title sequences, lower thirds or kinetic typography.
- Animated logos, social motion assets or data visuals.
- Adding graphics and transitions to a video.

Not for: 3D character animation (use `3d-animation`) or live-action editing (use `film-editing`).

## Procedure
1. Confirm the deliverable: duration, resolution, frame rate, aspect ratios, brand assets and audio.
2. Write a short brief: message, style references, animation principles and constraints.
3. Storyboard key frames and timing: in, hold, out; set grid and safe zones.
4. Design in the tool: type, colour, shapes, easing and transitions; keep text legible at mobile size.
5. Animate with consistent timing; review in motion for jitter, clipping and off-brand elements.
6. Export per platform (codec, bitrate, alpha where needed); use `ffmpeg` to encode or transcode and verify duration and specs.

## Pitfalls
- Type too small to read on mobile.
- Inconsistent easing across elements.
- Exporting without checking final duration and audio sync.

## Verification
- The deliverable matches the brief (duration, aspect ratio, format).
- Type is legible at target size and brand assets are correct.
- Exported files are checked against the target platform specs.
