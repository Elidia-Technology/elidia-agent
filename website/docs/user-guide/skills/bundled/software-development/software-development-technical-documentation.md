---
title: "Technical Documentation — Write technical documentation — architecture, APIs, runbooks, guides and doc maintenance"
sidebar_label: "Technical Documentation"
description: "Write technical documentation — architecture, APIs, runbooks, guides and doc maintenance"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Technical Documentation

Write technical documentation — architecture, APIs, runbooks, guides and doc maintenance.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/technical-documentation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `documentation`, `docs`, `runbooks`, `guides` |
| Related skills | [`technical-writing`](/docs/user-guide/skills/bundled/marketing/marketing-technical-writing), [`code-wiki`](/docs/user-guide/skills/optional/software-development/software-development-code-wiki), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture), [`api-development`](/docs/user-guide/skills/bundled/software-development/software-development-api-development), [`content-strategy`](/docs/user-guide/skills/bundled/marketing/marketing-content-strategy) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Technical Documentation

Technical documentation explains how a system works, how to use it and how to operate it. Good documentation is accurate, structured for its reader and kept current with the code. It is a product, not an afterthought.

Knowledge-only: no software is required.

## When to Use
- Writing architecture notes, API references or developer guides.
- Writing runbooks and operational procedures.
- Documenting a change or a new feature.
- Reviewing documentation for accuracy and gaps.

Not for: marketing or persuasive copy (use `copywriting`), or generating codebase wikis with diagrams (use `code-wiki`).

## Procedure
1. Identify the reader and the task they need to complete; write for that task, not for the author.
2. Choose the document type: concept, how-to guide, reference or runbook.
3. Structure with a clear title, purpose statement, prerequisites and step-by-step instructions.
4. Use real commands, paths and examples that were run, not invented ones.
5. Document architecture with boundaries, data flow and decisions; keep diagrams simple and current.
6. For runbooks, include triggers, steps, verification and escalation.
7. State limitations, known issues and assumptions explicitly.
8. Review against the code and update when the implementation changes.

## Pitfalls
- Writing from memory without checking the code or running the commands.
- Mixing reference material into a tutorial.
- Outdated commands, paths or screenshots.
- Missing prerequisites or expected results.
- Documentation that describes intent rather than what the system does.
- No owner or update trigger for the document.
- Writing for an imagined expert instead of the stated reader.

## Verification
- The reader's task is stated and can be completed from the document.
- Commands and examples are verified against the real system.
- Structure matches the document type.
- Limitations and assumptions are stated.
- The document is reviewed for currency and has an owner.
- A reader who follows it can reach the stated result.
