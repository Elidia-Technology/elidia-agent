---
name: podcast-production
description: "Produce a podcast — planning, recording, editing, levels, chapters and publishing."
version: 1.0.0
platforms: [linux, macos, windows]
prerequisites:
  commands: [ffmpeg]
metadata:
  elidia:
    tags: [podcast, audio, production, editing, publishing]
    related_skills: [voiceover-production, audio-engineering, mixing, whisper]
    category: media
    requires_toolsets: [terminal]
---

# Podcast Production

The `ffmpeg` command-line tool must be installed and on PATH for editing, loudness processing and export (the skill declares it as a prerequisite and the skill catalogue checks it). Recording software or a DAW (Audacity, Adobe Audition, Logic Pro, Reaper or similar) must be installed by the user for interactive work; the agent cannot verify that a desktop application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Planning a podcast episode or series format.
- Editing a recorded conversation into a publishable episode.
- Setting loudness, chapters and metadata before publishing.

Not for: recording a voiceover performance (use `voiceover-production`) or repairing badly damaged audio (use `audio-restoration`).

## Procedure
1. Confirm format, target runtime, episode structure, host and guest details, and the publishing platform's audio spec.
2. Plan the recording: separate tracks per speaker, a backup recorder, quiet room and headphone monitoring.
3. Record; keep raw tracks untouched and copy them before editing.
4. Edit in `ffmpeg` or the user's editor: trim false starts, tighten pauses, remove interruptions and assemble intro, interview, outro.
5. Clean the sound: high-pass rumble, reduce noise lightly, balance speakers.
6. Set loudness to the platform's target — commonly around -16 LUFS for stereo or -19 LUFS for mono, confirm the current spec — and limit true peak.
7. Add chapters, title, description, episode number and show notes metadata; export MP3 or the platform's format.

## Pitfalls
- Recording everyone to one track, leaving no way to fix one speaker.
- No backup recording; a crash loses the episode.
- Over-processing with heavy noise reduction that makes voices watery.
- Guessing the platform's loudness spec instead of checking it.

## Verification
- Every speaker's track is checked before editing.
- Measured loudness and true peak from `ffmpeg ebur128` match the platform spec.
- Export format, sample rate, bitrate and metadata match the publishing platform.
