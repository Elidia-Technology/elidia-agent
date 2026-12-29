---
name: performance-optimization
description: "Optimize performance — profiling, bottlenecks, load testing, caching and measured improvements."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, performance, profiling, load-testing, caching]
    related_skills: [database-optimization, software-testing, distributed-systems-engineering, backend-development, quality-assurance]
    category: software-development
    requires_toolsets: [terminal]
---

# Performance Optimization

Performance optimization finds the real bottleneck and fixes it with measured results: profiling, load testing, caching, and verifying that the change improved the metric that matters.

The application, its dependencies and test environments must be provided by the user; the agent cannot verify that a benchmark environment or representative data exists — confirm with the user before drawing conclusions from measurements.

## When to Use
- A page, API or job is slower than its target.
- Planning a load test or capacity change.
- Reviewing a change for performance risk.
- Reducing cost of compute or bandwidth.

Not for: database query tuning alone (use `database-optimization`), or designing for scale across services (use `distributed-systems-engineering`).

## Procedure
1. Define the target metric and the current baseline with a measurement method.
2. Profile to find where time or memory is spent; do not guess.
3. Fix the largest bottleneck first, then re-measure.
4. Consider the common causes: unnecessary work, N+1 calls, blocking I/O, missing caching, large payloads and re-renders.
5. Cache only what is safe to cache, with invalidation and expiry.
6. Run load tests with representative traffic and observe latency percentiles and error rates.
7. Keep changes small so each improvement is attributable.
8. Record before and after with the same method.

## Pitfalls
- Optimizing without profiling.
- Measuring only averages and missing tail latency.
- Caching data that changes or is user-specific.
- Improving a component that is not the bottleneck.
- Load testing with unrealistically small data.
- Changing behavior to make a benchmark pass.

## Verification
- The target metric and baseline are defined.
- Profiles identify the bottleneck.
- Before and after are measured the same way.
- Load tests use representative data.
- No correctness or security regression is introduced.
