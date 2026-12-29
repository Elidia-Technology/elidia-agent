---
title: "Distributed Systems Engineering"
sidebar_label: "Distributed Systems Engineering"
description: "Design distributed systems — consistency, partitioning, replication, retries and failure handling"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Distributed Systems Engineering

Design distributed systems — consistency, partitioning, replication, retries and failure handling.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/distributed-systems-engineering` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `distributed`, `consistency`, `replication`, `reliability` |
| Related skills | [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture), [`microservices-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-microservices-architecture), [`database-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-database-architecture), [`system-integration`](/docs/user-guide/skills/bundled/software-development/software-development-system-integration), [`cloud-architecture`](/docs/user-guide/skills/optional/software-development/software-development-cloud-architecture) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Distributed Systems Engineering

Distributed systems engineering designs software that runs across multiple machines or services: how data is partitioned and replicated, how components coordinate, and how the system behaves when the network and nodes fail. Failure is normal, not exceptional, and the design must account for it.

Knowledge-only: no software is required.

## When to Use
- Designing a system that spans multiple services, nodes or regions.
- Choosing a consistency or replication model.
- Handling retries, timeouts, partial failures and idempotency.
- Reviewing a distributed design for correctness risks.
- Investigating data inconsistency or duplicate processing.

Not for: splitting an application into services (use `microservices-architecture`), connecting third-party systems (use `system-integration`), or single-service design (use `software-architecture`).

## Procedure
1. State the consistency requirements per operation: what may be stale, and for how long.
2. Choose partitioning and replication to meet those requirements, and name the trade-off.
3. Define timeouts, retries with backoff and jitter, and idempotency keys for retried operations.
4. Design failure handling: what happens when a node, the network or a dependency is slow or unavailable.
5. Avoid distributed transactions where possible; use sagas or outbox patterns with compensation.
6. Make coordination explicit: leader election, locks or consensus only where required.
7. Add observability: tracing across hops, latency percentiles, error rates and queue depth.
8. Test failure modes deliberately: partition, slow dependency, node loss and replay.

## Pitfalls
- Assuming the network is reliable or calls are instantaneous.
- Retrying non-idempotent operations and duplicating side effects.
- Strong consistency assumed where the chosen store is eventually consistent.
- Locks without expiry or fencing tokens.
- Clock assumptions across nodes.
- No backpressure when consumers fall behind.
- Metrics that only show averages and hide tail latency.

## Verification
- Consistency requirements are stated per operation.
- Retries are safe through idempotency.
- Failure modes are tested, not only described.
- Tracing covers the full request path.
- Partition and replication trade-offs are recorded.
- The system behaves correctly under induced failure.
