---
title: "Environment Design"
sidebar_label: "Environment Design"
description: "Design game environments — world building, biome, architecture, lighting, set dressing and navigation"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Environment Design

Design game environments — world building, biome, architecture, lighting, set dressing and navigation.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/gaming/environment-design` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `gaming`, `environment`, `art`, `world-building`, `level` |
| Related skills | [`character-design`](/docs/user-guide/skills/bundled/gaming/gaming-character-design), [`level-design`](/docs/user-guide/skills/bundled/gaming/gaming-level-design), [`lighting-design`](/docs/user-guide/skills/bundled/media/media-lighting-design), [`3d-animation`](/docs/user-guide/skills/optional/media/media-3d-animation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Environment Design

Environment design builds the world the player moves through: biome, architecture, landmarks, lighting and set dressing. The work is to make spaces readable for navigation, consistent in style, and affordable in memory and draw calls.

Knowledge-only: no software is required.

## When to Use
- Designing a game world, zone, biome or hub area.
- Creating a kit of modular environment pieces and set dressing.
- Planning lighting mood and time-of-day for a scene.
- Briefing environment artists or level designers.

Not for: the playable layout and flow (use `level-design`), character art (use `character-design`), or shader work (use `shader-development`).

## Procedure
1. Define the biome, climate, culture and gameplay function of the area.
2. Set the visual rules: palette, material language, scale and architecture style.
3. Build a modular kit: tiles, walls, props, decals and foliage with shared budgets.
4. Place landmarks and navigation cues so players can orient without UI.
5. Plan lighting: key, fill, ambient, time of day and the mood for each state.
6. Check navigation affordances: walkable paths, cover, sightlines and choke points.
7. Set budgets: texture size, polygon count, instance count and streaming.

## Pitfalls
- Unique hero assets everywhere, blowing memory and draw-call budgets.
- Landmarks missing, so the player gets lost without a minimap.
- Lighting that looks good in a screenshot but hides gameplay paths.
- Scale mismatch between character, doors, props and architecture.
- Kit pieces that do not tile or snap to the grid.

## Verification
- The kit has named pieces, shared materials and stated budgets.
- Landmarks and navigation cues let a new player orient themselves.
- Lighting states are defined and checked against readability.
- Scale is verified against the character reference.
- Streaming and memory budgets are documented.
