---
name: promo-video-production
description: "Produce a promotional video — plan, script, assemble, brand and export for web and social."
version: 1.0.0
platforms: [linux, macos, windows]
prerequisites:
  commands: [ffmpeg]
metadata:
  elidia:
    tags: [advertising, video, promo, production]
    related_skills: [video-ad-production, commercial-scriptwriting, motion-graphics, ad-storyboarding]
    category: media
    requires_toolsets: [terminal]
---

# Promo Video Production

The `ffmpeg` command-line tool must be installed and on PATH for the CLI steps (the skill declares it as a prerequisite and the skill catalogue checks it). A desktop editing or design application (DaVinci Resolve, Adobe Premiere Pro, Final Cut Pro, Adobe After Effects or similar) must be installed by the user for interactive work; the agent cannot verify that a GUI application is installed — confirm with the user before giving application-specific steps.

## When to Use
- Creating a promo for a product, launch, event or startup.
- Making a website hero video or social cutdowns.
- Turning existing footage and assets into a short promo.

Not for: full commercial campaign strategy (use `advertising-strategy`) or a TV spot (use `video-ad-production`).

## Procedure
1. Confirm the goal, audience, runtime (commonly 30 to 90 seconds), channels and brand assets.
2. Write a short script or outline: hook, problem, solution, proof and CTA; plan visuals per line.
3. Plan assets: existing footage, screen recordings, product shots, stock, graphics and music.
4. Assemble: cut to the script, pace to the music and add captions and brand elements.
5. Add motion graphics and transitions sparingly; keep text legible on mobile.
6. Mix audio to loudness spec; export versions for web and social (16:9, 9:16, 1:1).
7. Verify each export's duration, specs and brand accuracy.

## Pitfalls
- A promo longer than its message needs.
- Unlicensed music or stock assets.
- No captions; much social viewing is muted.

## Verification
- Every export matches the channel spec and includes captions.
- Assets are licensed or supplied by the user.
- Brand elements and the CTA are present.
