---
name: database-architecture
description: "Design database schemas — data models, normalisation, keys, indexing and migrations."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, database, schema, data-model, migrations]
    related_skills: [database-optimization, backend-development, software-architecture, distributed-systems-engineering, data-protection-compliance]
    category: software-development
---

# Database Architecture

Database architecture designs how data is stored, related and accessed: the data model, keys and constraints, indexing strategy and the migrations that evolve the schema safely. A sound schema makes correct behaviour easy and wrong data hard.

Knowledge-only: no software is required.

## When to Use
- Designing a schema for a new application or module.
- Modelling relationships, ownership and lifecycle of records.
- Choosing keys, constraints and indexes.
- Planning a schema migration and rollback.
- Reviewing a data model for correctness or performance risks.

Not for: query tuning and execution-plan analysis (use `database-optimization`), or service-level design (use `software-architecture`).

## Procedure
1. Collect the entities, their attributes, relationships and the queries the application must run.
2. Normalise to remove duplication and update anomalies; denormalise only where a measured access pattern requires it.
3. Choose primary keys and natural or surrogate keys; define foreign keys and ownership.
4. Add constraints for required fields, uniqueness and valid ranges; enforce them in the database, not only in code.
5. Index for the actual query patterns, covering filters and joins, and avoid redundant indexes.
6. Model lifecycle: creation, update, soft delete or archive, and retention.
7. Write migrations that are safe to run online: expand, backfill, then contract; provide rollback steps.
8. Verify the model against the queries and sample data before release.

## Pitfalls
- Storing the same fact in several tables without a source of truth.
- Constraints enforced only in application code.
- Indexing every column or indexing without a matching query.
- Migrations that lock large tables or cannot be rolled back.
- Missing foreign keys or orphan records.
- Sensitive data stored without encryption or access control.
- No plan for data growth and retention.

## Verification
- Every entity and relationship is documented.
- Constraints enforce uniqueness, required fields and references.
- Indexes match the query patterns.
- Migrations include rollback and were tested on a copy.
- Sensitive data handling and retention are defined.
- The schema is verified against representative queries.
