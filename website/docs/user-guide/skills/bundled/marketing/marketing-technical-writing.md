---
title: "Technical Writing — Write technical documentation — procedures, references and troubleshooting that stay accurate"
sidebar_label: "Technical Writing"
description: "Write technical documentation — procedures, references and troubleshooting that stay accurate"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Technical Writing

Write technical documentation — procedures, references and troubleshooting that stay accurate.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/marketing/technical-writing` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `marketing`, `technical-writing`, `documentation`, `docs`, `procedures` |
| Related skills | [`content-writing`](/docs/user-guide/skills/bundled/marketing/marketing-content-writing), [`copywriting`](/docs/user-guide/skills/bundled/marketing/marketing-copywriting), [`codebase-inspection`](/docs/user-guide/skills/bundled/github/github-codebase-inspection), [`research-paper-writing`](/docs/user-guide/skills/bundled/research/research-research-paper-writing) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Technical Writing

Technical writing makes a product or system understandable to the person who has to use it. This skill covers task-based structure, procedures, reference material and review with the people who know the system.

Knowledge-only: no software is required.

## When to Use
- Writing or reviewing user documentation, runbooks or API references.
- Turning an engineering explanation into a procedure a user can follow.
- Structuring troubleshooting content.
- Reviewing docs for accuracy before release.

Not for: marketing or brand copy (use `copywriting`), general editorial content (use `content-writing`), or deciding the content plan (use `content-strategy`).

## Procedure
1. Identify the audience, their task and their existing knowledge.
2. Gather the source of truth — code, config, tests or a subject-matter expert.
3. Organise by task: prerequisites, steps, expected result and next steps.
4. Write procedures with exact commands, inputs and outputs; note version constraints.
5. Write reference sections as tables or lists, not prose paragraphs.
6. Add troubleshooting for the common failure modes and how to verify a fix.
7. Have an engineer or the product owner review for accuracy before publishing.

## Pitfalls
- Writing from memory instead of the current source of truth.
- Mixing explanation, procedure and reference in one unstructured block.
- Omitting prerequisites or expected output.
- Documenting a UI label that has changed since the draft.
- Publishing without technical review.

## Verification
- The task and audience are stated.
- Commands and values are taken from the current source of truth.
- A reader can complete the task without external context.
- A technical reviewer has signed off on accuracy.
