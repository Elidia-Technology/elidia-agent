---
name: marketing-automation
description: "Design marketing automation workflows — triggers, segmentation and QA before launch."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [marketing, automation, workflows, lifecycle, ops]
    related_skills: [email-marketing, crm-management, lead-generation, campaign-performance-analysis]
    category: marketing
    requires_toolsets: [terminal]
---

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
