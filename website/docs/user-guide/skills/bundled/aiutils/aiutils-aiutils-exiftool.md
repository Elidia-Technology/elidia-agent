---
title: "Aiutils Exiftool"
sidebar_label: "Aiutils Exiftool"
description: "Local-first metadata forensics using exiftool — extract EXIF, GPS, IPTC, XMP, camera/lens ID, and embedded thumbnails from any file on the user's device"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Aiutils Exiftool

Local-first metadata forensics using exiftool — extract EXIF, GPS, IPTC, XMP, camera/lens ID, and embedded thumbnails from any file on the user's device. Nothing is uploaded.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/aiutils/aiutils-exiftool` |
| Version | `1.0.0` |
| Author | Elidia Agent |
| License | MIT |
| Platforms | linux, macos, windows |
| Tags | `forensics`, `metadata`, `exif`, `gps`, `exiftool`, `local-only`, `privacy`, `evidence` |
| Related skills | [`aiutils-evidentia`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-evidentia), [`aiutils-cyberchef`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-cyberchef) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# exiftool metadata forensics (local-first)

Extract comprehensive metadata from any file on the user's device using **exiftool**
(Phil Harvey, https://exiftool.org) — the industry-standard forensic metadata reader
supporting 100+ formats. Everything runs on-device. The file never leaves the machine.

## Hard boundary — read this first

**Local-only.** The file is a local path on the user's machine. Run exiftool locally.

- **Never** upload the file or its extracted metadata to any remote service.
- **Never** send file bytes, hashes, GPS coordinates, or metadata to the cloud.
- exiftool is a local binary — invoke it as a subprocess on the local file path.

## What exiftool extracts

exiftool reads metadata that format-specific parsers miss:

| Category | What it captures |
|----------|-----------------|
| **EXIF** | Camera make/model, lens, exposure, ISO, aperture, timestamps, orientation |
| **GPS** | Latitude, longitude, altitude, GPS timestamp, GPS version |
| **IPTC** | Caption, keywords, copyright, creator, location |
| **XMP** | Software tags, editing history, ratings, labels |
| **Maker notes** | Camera-proprietary data (Canon, Nikon, Sony, etc.) |
| **Video/Audio** | Container metadata, codec info, duration, creation tools |
| **Documents** | PDF/Office metadata, author, producer, creation/modification dates |
| **Embedded** | Thumbnails, preview images, embedded audio |

## When to use this skill

The user has local files and wants to:
- Extract all metadata for forensic analysis
- Check GPS coordinates and timestamps
- Identify the camera/device that created a file
- Detect editing software traces
- Extract embedded thumbnails
- Analyze video/audio container metadata
- Perform timestamp forensics across multiple files

## Workflow

### 1. Verify exiftool is installed

```bash
exiftool -ver
```

If not installed:
- **macOS**: `brew install exiftool`
- **Ubuntu/Debian**: `sudo apt-get install libimage-exiftool-perl`
- **Windows**: Download from https://exiftool.org

If exiftool is not available, report honestly: "exiftool is not installed. Install it with [platform command] to use this capability."

### 2. Extract all metadata (structured JSON)

```bash
exiftool -json -a -G1 -n -s <file>
```

Flags explained:
- `-json` — structured JSON output (parse with `json.loads()`)
- `-a` — extract ALL tags including duplicates across groups
- `-G1` — group tags by family 1 (EXIF, GPS, IPTC, XMP, etc.)
- `-n` — numeric output for coordinates (no DMS conversion)
- `-s` — short tag names (no verbose descriptions)

### 3. Extract specific metadata categories

**GPS coordinates:**
```bash
exiftool -gps:all -n <file>
```

**Camera/lens identification:**
```bash
exiftool -Make -Model -LensMake -LensModel <file>
```

**All timestamps:**
```bash
exiftool -DateTimeOriginal -CreateDate -ModifyDate -GPSDateTime <file>
```

**Editing software traces:**
```bash
exiftool -Software -ProcessingSoftware -Writer-Software <file>
```

**Embedded thumbnail:**
```bash
exiftool -ThumbnailImage -b <file> > thumbnail.jpg
```

**Video/audio container info:**
```bash
exiftool -VideoCodec -AudioCodec -Duration -ImageSize <file>
```

### 4. Analyze findings honestly

**GPS presence:** Report coordinates as facts. GPS presence does NOT prove the photo was taken there — coordinates can be spoofed or inherited from a different location.

**Timestamps:** EXIF timestamps reflect the writing tool's clock, not necessarily capture time. GPS timestamp and EXIF DateTimeOriginal may differ legitimately (clock drift, time zones).

**Editing software:** Software tags indicate the last tool to write the file. Presence of "Adobe Photoshop" does NOT prove content was manipulated — a file can be opened and re-saved without changes.

**Missing metadata:** Absence of EXIF/GPS is common (web downloads strip metadata). Never treat missing metadata as proof of manipulation.

### 5. Batch processing (multiple files)

```bash
# All metadata for all files in a directory
exiftool -json -a -G1 -n -s -r <directory>/

# Extract only GPS from all images
exiftool -gps:all -n -r -ext jpg -ext png <directory>/

# Find files with editing software
exiftool -if '$Software' -Software -FileName -r <directory>/
```

## Honesty rules

- **Never** claim a file is "authentic" or "untampered" based on metadata alone.
- **Never** claim GPS coordinates prove location — they are self-reported by the device.
- **Never** treat editing software presence as proof of manipulation.
- **Always** state limitations: metadata reflects what the file claims, not ground truth.
- **Always** report absent metadata as absent — not as evidence of anything.
- **Cite the technique**: "exiftool 13.x" for every finding.

## Integration with other skills

- **aiutils-evidentia**: Use exiftool output as input to the forensic analysis workflow. The ExifToolEngine in the Evidentia AI portal uses the same exiftool binary server-side.
- **aiutils-cyberchef**: Use CyberChef for byte-level analysis of extracted metadata (decode base64, parse certificates, analyze entropy).

## Common forensic patterns

### Detect metadata stripping
```bash
# File with zero EXIF but valid image data = likely stripped
exiftool -EXIF:all <file>
# If empty but image opens fine → metadata was removed
```

### Timestamp inconsistency detection
```bash
# Compare GPS timestamp vs EXIF DateTimeOriginal
exiftool -GPSDateTime -DateTimeOriginal -CreateDate <file>
# Difference >60s may indicate re-processing (report as SUSPICIOUS, not proof)
```

### Device identification
```bash
# Camera/lens fingerprint for provenance
exiftool -Make -Model -LensModel -SerialNumber -InternalSerialNumber <file>
```

### Geolocation extraction
```bash
# Full GPS data with altitude
exiftool -gps:all -n <file>
# Reverse geocode offline using a local dataset (do NOT use online services)
```
