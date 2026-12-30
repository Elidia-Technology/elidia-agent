---
name: astrophotography
description: "Astrophotography — planning, acquisition, calibration frames, stacking and post-processing."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [astrophotography, imaging, stacking, calibration, telescopes]
    related_skills: [telescope-data-interpretation, astronomy-research, astronomical-data-analysis, commercial-photography]
    category: space
    requires_toolsets: [terminal]
---

# Astrophotography

Astrophotography is a data problem as much as an imaging one: plan the target, acquire calibrated frames, stack them and process the result without inventing detail. The terminal toolset lets the agent run stacking and processing software (e.g. Siril, DeepSkyStacker, PixInsight, Python) and inspect files.

Software, camera, mount and location details must be supplied by the user; the agent cannot verify that an application, driver or location is configured — confirm with the user before giving environment-specific steps.

## When to Use
- Planning a deep-sky, lunar, planetary or solar imaging session.
- Choosing exposure, gain, offset, dithering and calibration frames.
- Stacking and processing lights with calibration frames.
- Diagnosing tracking, guiding or focusing problems.

Not for: scientific measurement of a dataset (use `astronomical-data-analysis`), or telescope reduction diagnostics (use `telescope-data-interpretation`).

## Procedure
1. Confirm the target, location, date, equipment and light-pollution level.
2. Check observability: altitude, moon phase, seeing, transparency and weather.
3. Choose exposure and gain for the sky background and read noise; plan dithering.
4. Capture calibration frames — bias, dark and flat — matching the lights.
5. Stack with outlier rejection and align on stars; check registration and star shape.
6. Process conservatively: gradient removal, colour calibration, stretching and noise reduction without fabricating structure.
7. Record the workflow and equipment so the result is reproducible.

## Pitfalls
- Stretching or sharpening until noise looks like detail.
- Using mismatched calibration frames (temperature, exposure, filter).
- Ignoring moon, light pollution or dew.
- Guiding errors that show as elongated stars.
- Looking at the Sun without a certified solar filter — this is dangerous.

## Verification
- Target, location, date and equipment are recorded.
- Calibration frames match the lights.
- Stacking and processing steps are reproducible.
- Noise and artifacts are checked before judging detail.
- Safety warnings for solar imaging are stated.
