---
name: mixing
description: "Mix a multitrack session — balance, EQ, dynamics, space and automation to a clear mix."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [audio, mixing, balance, eq, dynamics]
    related_skills: [audio-engineering, mastering, music-production, sound-design]
    category: media
    requires_toolsets: [terminal]
---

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
