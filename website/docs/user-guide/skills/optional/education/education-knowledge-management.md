---
title: "Knowledge Management — Capture, organise and retrieve personal or team knowledge with notes, links and review"
sidebar_label: "Knowledge Management"
description: "Capture, organise and retrieve personal or team knowledge with notes, links and review"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Knowledge Management

Capture, organise and retrieve personal or team knowledge with notes, links and review.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/education/knowledge-management` |
| Path | `optional-skills/education/knowledge-management` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `education`, `knowledge`, `notes`, `pkm` |
| Related skills | [`obsidian`](/docs/user-guide/skills/bundled/note-taking/note-taking-obsidian), [`notion`](/docs/user-guide/skills/bundled/productivity/productivity-notion), [`aiutils-knowledge-base`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-knowledge-base), [`memento-flashcards`](/docs/user-guide/skills/optional/productivity/productivity-memento-flashcards), [`siyuan`](/docs/user-guide/skills/optional/productivity/productivity-siyuan) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Knowledge Management

Knowledge management builds a personal or team system for capturing, organising and retrieving what you learn and decide. It is software-driven: a notes app, vault or wiki and the terminal are used to store and query notes.

Notes apps, vaults or knowledge bases must be installed or supplied by the user; the agent cannot verify that a vault, sync service or search index is configured — confirm with the user before giving tool-specific steps. Work from the notes or files the user supplies, and respect access permissions on shared spaces.

## When to Use
- Setting up or overhauling a personal knowledge base.
- Designing capture, organisation and retrieval habits.
- Migrating or consolidating notes across tools.
- Reviewing a knowledge system that has become a dumping ground.

Not for: flashcard review alone (use `memento-flashcards`), a specific notes app's setup (use `obsidian`, `notion` or `siyuan`), or a shared knowledge-base service (use `aiutils-knowledge-base`).

## Procedure
1. Clarify the purpose: what knowledge is kept, for whom and how often it is retrieved.
2. Choose a small number of capture entry points and note types.
3. Design a simple organisation scheme (folders, tags or links) and naming conventions.
4. Define a review habit for processing and pruning notes.
5. Set up the chosen tool or vault and test capture and retrieval end to end.
6. Migrate existing notes in batches, checking links and duplicates.
7. Review usage after a few weeks and simplify what is not used.

## Pitfalls
- Designing an elaborate taxonomy before there is content.
- Capturing everything without a retrieval habit.
- Using tags, folders and links inconsistently.
- Migrating without a backup or link check.
- Assuming sync or sharing is configured without confirming it.

## Verification
- The purpose, capture points and note types are documented.
- Capture and retrieval are tested in the chosen tool.
- A review and pruning habit exists.
- Migration preserves links and avoids duplicates.
