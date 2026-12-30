---
title: "Marketing Automation — Design marketing automation workflows — triggers, segmentation and QA before launch"
sidebar_label: "Marketing Automation"
description: "Design marketing automation workflows — triggers, segmentation and QA before launch"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Marketing Automation

Design marketing automation workflows — triggers, segmentation and QA before launch.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/marketing/marketing-automation` |
| Path | `optional-skills/marketing/marketing-automation` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `marketing`, `automation`, `workflows`, `lifecycle`, `ops` |
| Related skills | [`email-marketing`](/docs/user-guide/skills/optional/marketing/marketing-email-marketing), [`crm-management`](/docs/user-guide/skills/optional/marketing/marketing-crm-management), [`lead-generation`](/docs/user-guide/skills/bundled/marketing/marketing-lead-generation), [`campaign-performance-analysis`](/docs/user-guide/skills/optional/marketing/marketing-campaign-performance-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Marketing Automation

Marketing automation runs lifecycle journeys reliably — but only if the triggers, conditions and exit rules are designed and tested first. This skill covers workflow design and quality assurance.

An automation platform, its API or its configuration must be provided or made accessible by the user; the agent cannot verify that a platform is connected or that a workflow is live — confirm with the user before giving environment-specific steps.

## When to Use
- Designing a lifecycle or lead-nurturing workflow.
- Reviewing an existing workflow for logic errors or gaps.
- Testing a workflow before it goes live.
- Diagnosing why a workflow is not firing or is double-sending.

Not for: writing the email content itself (use `email-marketing`), managing CRM records (use `crm-management`), or lead capture design (use `lead-generation`).

## Procedure
1. Map the lifecycle stages and the event that should trigger each workflow.
2. Define the audience and the entry/exit conditions, including suppression rules.
3. Build the flow: trigger, conditions, delays, actions and branch logic.
4. Write the content for each step and the fallback path when a step fails.
5. QA with test records: check timing, branching, duplicates and exit conditions.
6. Launch on a small segment first and monitor error logs and send rates.
7. Measure the workflow against its goal and review quarterly.

## Pitfalls
- Building a workflow with no exit condition, so contacts loop.
- Testing with real customer records instead of test records.
- Ignoring time zones, delays and send caps.
- No suppression rules for unsubscribed or active customers.
- Treating an automation as set-and-forget.

## Verification
- Triggers, conditions and exit rules are documented.
- Test records exercise every branch and the fallback path.
- Suppression and consent rules are applied.
- Monitoring is in place for errors and send volume.
