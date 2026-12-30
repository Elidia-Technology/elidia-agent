---
title: "Cloud Architecture — Design cloud architecture — providers, networking, compute, storage, cost and resilience"
sidebar_label: "Cloud Architecture"
description: "Design cloud architecture — providers, networking, compute, storage, cost and resilience"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Cloud Architecture

Design cloud architecture — providers, networking, compute, storage, cost and resilience.

## Skill metadata

| | |
|---|---|
| Source | Optional — install with `elidia skills install official/software-development/cloud-architecture` |
| Path | `optional-skills/software-development/cloud-architecture` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `cloud`, `architecture`, `networking`, `cost` |
| Related skills | [`devops-engineering`](/docs/user-guide/skills/optional/software-development/software-development-devops-engineering), [`ci-cd-engineering`](/docs/user-guide/skills/optional/software-development/software-development-ci-cd-engineering), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture), [`distributed-systems-engineering`](/docs/user-guide/skills/bundled/software-development/software-development-distributed-systems-engineering), [`application-security`](/docs/user-guide/skills/optional/software-development/software-development-application-security) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Cloud Architecture

Cloud architecture designs how a system runs on cloud infrastructure: the provider and services, network boundaries, compute and storage choices, identity and access, cost and resilience.

Cloud accounts, regions and provider access must be supplied by the user; the agent cannot verify that an account, quota or service is available — confirm with the user before giving provider-specific commands, and never create or delete resources without approval.

## When to Use
- Choosing cloud services and a deployment topology for a system.
- Designing network boundaries, identity and access.
- Reviewing a cloud design for cost, resilience or security risks.
- Planning multi-region or disaster recovery.

Not for: deploying and operating services day to day (use `devops-engineering`), pipeline automation (use `ci-cd-engineering`), or security testing (use `application-security`).

## Procedure
1. State the workload: traffic profile, data sensitivity, availability target, budget and compliance requirements.
2. Map components to managed services where they reduce operational burden without hiding requirements.
3. Design network boundaries: public and private subnets, ingress and egress, and least-privilege identity.
4. Choose compute, storage and database options from the workload, and size with measured numbers.
5. Plan resilience: redundancy, backups, disaster recovery and failure testing.
6. Estimate cost per component and identify the main cost drivers.
7. Review the design for single points of failure and data exposure.
8. Verify assumptions with the provider's documentation or a small prototype.

## Pitfalls
- Choosing services before the workload and requirements are known.
- Public access by default on storage or databases.
- Broad IAM permissions for convenience.
- Ignoring egress and storage costs.
- Designing for availability without a backup and recovery test.
- Assuming quotas or service limits without checking.

## Verification
- Requirements and workload are documented.
- Network and identity boundaries follow least privilege.
- Cost estimate names its main drivers.
- Backups and recovery are planned and tested.
- Provider assumptions are verified, not assumed.
