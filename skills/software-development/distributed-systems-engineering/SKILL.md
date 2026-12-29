---
name: distributed-systems-engineering
description: "Design distributed systems — consistency, partitioning, replication, retries and failure handling."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, distributed, consistency, replication, reliability]
    related_skills: [software-architecture, microservices-architecture, database-architecture, system-integration, cloud-architecture]
    category: software-development
---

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
