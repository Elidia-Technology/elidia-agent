---
title: "Email Marketing — Plan and run email marketing — list health, segmentation, deliverability and campaigns"
sidebar_label: "Email Marketing"
description: "Plan and run email marketing — list health, segmentation, deliverability and campaigns"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Email Marketing

Plan and run email marketing — list health, segmentation, deliverability and campaigns.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/marketing/email-marketing` |
| Path | `optional-skills/marketing/email-marketing` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `marketing`, `email`, `campaigns`, `deliverability`, `segmentation` |
| Related skills | [`lead-generation`](/docs/user-guide/skills/bundled/marketing/marketing-lead-generation), [`marketing-automation`](/docs/user-guide/skills/optional/marketing/marketing-marketing-automation), [`conversion-rate-optimization`](/docs/user-guide/skills/optional/marketing/marketing-conversion-rate-optimization), [`campaign-performance-analysis`](/docs/user-guide/skills/optional/marketing/marketing-campaign-performance-analysis) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Email Marketing

Email marketing works when the list is healthy, the message is relevant and the sending domain is trusted. This skill covers list management, segmentation, deliverability and campaign design.

An email platform, its data export or its API must be provided or made accessible by the user; the agent cannot verify that a sending domain, list or platform is configured — confirm with the user before giving environment-specific steps. Handle subscriber data only as the user's policy and the applicable law permit.

## When to Use
- Planning or reviewing an email campaign or a lifecycle sequence.
- Cleaning and segmenting a subscriber list.
- Diagnosing deliverability or open-rate problems.
- Designing a test for subject lines, content or send time.

Not for: building automation workflows (use `marketing-automation`), lead capture design (use `lead-generation`), or broader campaign reporting (use `campaign-performance-analysis`).

## Procedure
1. Confirm the platform, list source, consent basis and applicable privacy rules.
2. Audit list health: bounces, inactive subscribers, duplicates and consent records.
3. Segment by behaviour, lifecycle stage and preferences rather than only demographics.
4. Check deliverability foundations: authentication (SPF, DKIM, DMARC), sending reputation and warm-up.
5. Design the campaign: goal, offer, structure, subject line and call to action.
6. Set up a test — one variable at a time — with a sample size that can be read.
7. Measure delivery, open, click, conversion and unsubscribe rates; clean up after.

## Pitfalls
- Emailing purchased or unconsented lists.
- Sending the same message to every segment.
- Skipping authentication or ignoring a reputation drop.
- Changing several variables at once in a test.
- Ignoring unsubscribes and spam complaints.

## Verification
- Consent basis and privacy rules are confirmed.
- List health and segmentation are reported.
- Deliverability foundations are checked.
- Campaign metrics and unsubscribe handling are recorded.
