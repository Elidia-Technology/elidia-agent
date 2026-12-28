---
title: "Ad Performance Analysis"
sidebar_label: "Ad Performance Analysis"
description: "Analyse ad performance data — metrics, funnel, creative and audience — and recommend next tests"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Ad Performance Analysis

Analyse ad performance data — metrics, funnel, creative and audience — and recommend next tests.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/media/ad-performance-analysis` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `advertising`, `analytics`, `metrics`, `optimization` |
| Related skills | [`advertising-strategy`](/docs/user-guide/skills/bundled/media/media-advertising-strategy), [`social-ad-creation`](/docs/user-guide/skills/bundled/media/media-social-ad-creation), [`brand-campaign-development`](/docs/user-guide/skills/bundled/media/media-brand-campaign-development), [`product-ad-creation`](/docs/user-guide/skills/bundled/media/media-product-ad-creation) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Advertising Performance Analysis

Knowledge-only: no software is required. The user supplies exported data; the agent cannot log in to ad accounts.

## When to Use
- Reviewing campaign results from exported data.
- Diagnosing underperformance or comparing creatives.
- Planning optimisation and the next test.

Not for: accessing live ad accounts (the user must export the data).

## Procedure
1. Confirm the objective, data supplied (CSV, screenshots or platform export), date range and currency.
2. Check data quality first: missing dates, duplicate rows, tracking gaps and mismatched definitions.
3. Compute the funnel: impressions, clicks, CTR, CPC, sessions, conversions, CVR, CPA and ROAS as applicable.
4. Segment by creative, audience, placement and time to find what drives results.
5. Separate signal from noise: note sample size, seasonality and statistical limits; avoid over-claiming.
6. Recommend next tests, budget shifts and measurement fixes, with expected impact and uncertainty.

## Pitfalls
- Comparing metrics across platforms with different definitions.
- Calling a small-sample result a trend.
- Optimising a vanity metric that does not serve the objective.

## Verification
- Each metric is defined and computed from the supplied data.
- Data-quality issues are listed before conclusions.
- Recommendations name the evidence and the uncertainty.
