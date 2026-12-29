---
title: "Database Architecture — Design database schemas — data models, normalisation, keys, indexing and migrations"
sidebar_label: "Database Architecture"
description: "Design database schemas — data models, normalisation, keys, indexing and migrations"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Database Architecture

Design database schemas — data models, normalisation, keys, indexing and migrations.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/software-development/database-architecture` |
| Version | `1.0.0` |
| Platforms | linux, macos, windows |
| Tags | `software`, `database`, `schema`, `data-model`, `migrations` |
| Related skills | [`database-optimization`](/docs/user-guide/skills/optional/software-development/software-development-database-optimization), [`backend-development`](/docs/user-guide/skills/bundled/software-development/software-development-backend-development), [`software-architecture`](/docs/user-guide/skills/bundled/software-development/software-development-software-architecture), [`distributed-systems-engineering`](/docs/user-guide/skills/bundled/software-development/software-development-distributed-systems-engineering), [`data-protection-compliance`](/docs/user-guide/skills/bundled/legal/legal-data-protection-compliance) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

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
