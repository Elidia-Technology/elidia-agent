---
name: film-editing
description: "Edit film and video — assembly, pacing, trims, sound and delivery — with an NLE or FFmpeg."
version: 1.0.0
platforms: [linux, macos, windows]
prerequisites:
  commands: [ffmpeg]
metadata:
  elidia:
    tags: [film, editing, post-production, nle]
    related_skills: [color-grading, film-direction, cinematography, production-management]
    category: media
    requires_toolsets: [terminal]
---

# Film Editing

The `ffmpeg` command-line tool must be installed and on PATH for the CLI steps (the skill declares it as a prerequisite and the skill catalogue checks it). A desktop editing or design application (DaVinci Resolve, Adobe Premiere Pro, Final Cut Pro, Adobe After Effects or similar) must be installed by the user for interactive work; the agent cannot verify that a GUI application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Assembling or revising a cut of a film, video or ad.
- Fixing pacing, continuity or a scene that does not work.
- Transcoding, creating proxies or preparing delivery files.

Not for: grading (use `color-grading`) or VFX compositing (use `visual-effects`).

## Procedure
1. Ingest and organise: back up media, verify checksums, create proxies and use consistent naming.
2. Read the script and notes; assemble a rough cut in story order.
3. Review for story clarity; cut scenes or moments that do not earn their place.
4. Refine pacing shot by shot: trim heads and tails, cut on action and vary rhythm.
5. Add temp sound design and music; check audio levels and sync.
6. Export a review cut with timecode; collect notes and produce a revision list.
7. For CLI work, use `ffmpeg` to transcode, trim, concatenate or burn timecode; verify duration and format with `ffprobe`.

## Pitfalls
- Editing or overwriting source media; always work from copies or proxies.
- Cutting without checking continuity of action and eyeline.
- Exporting with the wrong frame rate, colour space or audio layout.

## Verification
- The cut matches the script and notes, or the differences are listed.
- Audio sync and levels are checked on the export.
- The export's duration, resolution and frame rate match the delivery spec.
