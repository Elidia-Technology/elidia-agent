---
name: audio-restoration
description: "Restore damaged or noisy audio — denoise, declick, de-hum, repair and remaster."
version: 1.0.0
platforms: [linux, macos, windows]
prerequisites:
  commands: [ffmpeg]
metadata:
  elidia:
    tags: [audio, restoration, repair, denoise, remaster]
    related_skills: [audio-engineering, mixing, mastering, film-editing]
    category: media
    requires_toolsets: [terminal]
---

# Audio Restoration

The `ffmpeg` command-line tool must be installed and on PATH for filtering, loudness and export (the skill declares it as a prerequisite and the skill catalogue checks it). A spectral editor or DAW (iZotope RX, Adobe Audition, Audacity or similar) must be installed by the user for interactive repair; the agent cannot verify that a desktop application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Cleaning a noisy, hummy, clicking or clipped recording.
- Restoring an old or damaged tape, vinyl or archival file.
- Preparing damaged audio for reuse in a film, podcast or release.

Not for: mixing a clean session (use `mixing`) or mastering a finished mix (use `mastering`).

## Procedure
1. Work on a copy; keep the original untouched and record every process applied.
2. Identify the damage: hiss, hum, clicks, clipping, dropouts, rumble or broadband noise — and its frequency range.
3. Repair in order of least damage first: de-hum (notch or `ffmpeg bandreject`), declick (`adeclick`), broadband noise reduction (`afftdn` or `anlmdn`).
4. Use spectral repair in the user's editor for isolated clicks and dropouts; keep the repair narrow.
5. Filter rumble with a gentle high-pass and correct tonal balance without over-brightening.
6. A/B against the original and check that music and speech are still natural.
7. Export at the highest reasonable quality; document the chain and remaining artefacts.

## Pitfalls
- Running heavy noise reduction that leaves the audio watery or metallic.
- Repairing a clipped signal as if the missing peaks could be recovered without artefacts.
- Overwriting the original file or losing the chain so the process cannot be undone.

## Verification
- The original file is unchanged and the process chain is documented.
- A/B listening notes record what improved and what artefacts remain.
- Export format and levels match the requested delivery.
