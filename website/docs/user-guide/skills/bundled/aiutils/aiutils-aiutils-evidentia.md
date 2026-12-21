---
title: "Aiutils Evidentia"
sidebar_label: "Aiutils Evidentia"
description: "Local-first digital evidence forensics on the user's own files — hash, verify, extract metadata and run deterministic tamper/authenticity checks on-device"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Aiutils Evidentia

Local-first digital evidence forensics on the user's own files — hash, verify, extract metadata and run deterministic tamper/authenticity checks on-device. Nothing is uploaded.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/aiutils/aiutils-evidentia` |
| Version | `1.0.0` |
| Author | Elidia Agent |
| License | MIT |
| Platforms | linux, macos, windows |
| Tags | `forensics`, `evidence`, `integrity`, `hashing`, `metadata`, `local-only`, `privacy` |
| Related skills | [`aiutils-knowledge-base`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-knowledge-base) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Digital evidence forensics (local-first)

Examine the user's own evidence files — images, video, audio, documents — **on their device**.
The original files never leave the machine: no upload, no remote AiUtils API, no cloud model
by default.

## Hard boundary — read this first

**Local-only.** The evidence file is a local path on the user's machine. Read it locally.

- **Never** call `aiutils_tool_execute` or any AiUtils Developer API — those upload the file.
- **Never** send the file, its bytes, its extracted text/frames, its hashes or its metadata
  to a remote service.
- If a step needs a model, require a **locally installed model**; if none is available, say so
  honestly. **Do not** fall back to a cloud model silently.

## The distinction that matters

Reading a file is not proof of anything. Keep two facts separate:

1. **Preservation** — establish a verified copy and a chain of custody (hash + record).
2. **Examination** — analyze the copy. Findings are measurements, not verdicts.

## When to use this skill

The user has local evidence files (a photo, video, recording, PDF) and wants them verified,
fingerprinted, metadata-extracted, or screened for tampering — without uploading them.

## Workflow

1. **Locate the file** — confirm the local path exists. Never fabricate a path or a result.
2. **Hash locally** — SHA-256 and SHA-512, streamed (never load the whole file into memory).
   This is the integrity anchor for every later re-hash.
3. **Identify the real format** — magic bytes / structural validation. A renamed file is still
   the format its bytes say; do not trust the extension.
4. **Extract metadata locally** — EXIF / container / document info, as real facts only.
   Record timestamps with an explicit timezone-unknown marker, never a fabricated UTC instant.
5. **Record a custody note** — action + hash + timestamp, append-only, on-device.
6. **Deterministic checks (local, no model)**:
   - Image: error-level analysis, noise residual, copy-move detection, DCT artifact.
   - Video: container/codec profile, scene segmentation, optical flow, AV-sync.
   - Audio: spectrogram, frequency, VAD, noise profile, format profile.
   - Document: PDF structure, metadata, encryption, text layer, embedded objects.
7. **Model checks (local model ONLY)** — VLM / deepfake / synthetic-speech. Require a locally
   installed model; if absent, report "not assessed" honestly. Never a fabricated verdict.
8. **Report locally** — write the report on-device: hashes, findings, methods, limitations.

## Honesty rules

- Never claim "definitely genuine" or "100% authentic". A classification is a measurement,
  not proof.
- A hash match proves byte identity against a reference — not that the content was authentic
  when it was created.
- Absent metadata / a failed check is reported as absent/failed — not silently omitted.
- Cite the method used (ELA, copy-move, DCT, spectrogram) for each finding. Never invent a
  technique or a confidence value a model did not produce.
