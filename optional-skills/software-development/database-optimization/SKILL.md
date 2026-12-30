---
name: database-optimization
description: "Optimize databases — query plans, indexing, schema tuning, connection pooling and load testing."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, database, optimization, sql, performance]
    related_skills: [database-architecture, backend-development, performance-optimization, distributed-systems-engineering, systematic-debugging]
    category: software-development
    requires_toolsets: [terminal]
---

# Database Optimization

Database optimization improves the speed and cost of database workloads by measuring where time is spent and fixing the cause: queries, indexes, schema, configuration or access patterns.

Database clients and access credentials must be supplied by the user; the agent cannot verify that a database instance, replication or production data is reachable — confirm with the user before running commands, and never run changes against production data without approval.

## When to Use
- A query or endpoint is slow and the cause is unknown.
- Reviewing indexes or schema for a known workload.
- Planning a load test or capacity change.
- Diagnosing connection or lock contention.

Not for: designing a schema from scratch (use `database-architecture`), or application-level performance (use `performance-optimization`).

## Procedure
1. Establish the baseline: measure query latency, throughput and resource use before changing anything.
2. Capture the slow queries and read their execution plans; look for sequential scans, bad joins and sort spills.
3. Fix the query first: select only needed columns, avoid functions on indexed columns and remove redundant work.
4. Add or adjust indexes for the measured access patterns; remove unused or duplicate indexes.
5. Check connection pooling, statement timeouts and lock contention.
6. Review schema changes and migration safety before applying them.
7. Re-measure after each change and record the before and after.
8. Test under representative load, not only single queries.

## Pitfalls
- Optimizing without a baseline or a measured target.
- Adding indexes for every slow query without checking write cost.
- Running experiments directly on production.
- Ignoring connection pool exhaustion and lock waits.
- Using production data in tests without access controls.
- Changing the schema without a rollback plan.

## Verification
- Baseline and after-change measurements are recorded.
- Execution plans show the expected index use.
- Index changes are justified by query patterns.
- Load testing uses representative data and traffic.
- No change is applied to production without approval and rollback.
