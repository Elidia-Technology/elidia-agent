---
name: log-analysis
description: "Analyse system and application logs — locate, filter, correlate, timeline and interpret events."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [system, logs, analysis, troubleshooting, journald, event-log]
    related_skills: [system-diagnostics, operating-system-troubleshooting, linux-administration, endpoint-security-management]
    category: system
---

# Log Analysis

Log analysis is reading system and application logs to answer a specific question: what happened, when, in what order, and why. It covers locating the right log, filtering noise, correlating sources and building a timeline.

Knowledge-only: no software is required.

## When to Use
- An incident occurred and you need the sequence of events.
- An error message must be traced to its source and first occurrence.
- A service or login failure needs explanation.
- Preparing an evidence summary for a fix or security review.

Not for: measuring resource health (use `system-diagnostics`), fixing the underlying fault (use `operating-system-troubleshooting`), or endpoint hardening (use `endpoint-security-management`).

## Procedure
1. State the question and the time window; convert local time to the timezone the logs use.
2. Locate the sources: system journal (`journalctl`), syslog, Windows Event Log, application logs, crash dumps or audit logs.
3. Filter by unit, process, severity, keyword or time range to reduce noise before reading.
4. Find the first occurrence of the error, not just the latest repeat.
5. Correlate across sources by timestamp and build a short timeline of events around the fault.
6. Interpret each entry: what generated it, what it means, and whether it is a cause or a consequence.
7. Report the evidence with timestamps and the exact message; state what is uncertain.

## Pitfalls
- Reading the newest error first instead of the first occurrence.
- Mixing timezones or clock skew between sources.
- Treating a later cascade of errors as independent causes.
- Losing the evidence by rotating or clearing logs before reading them.
- Quoting a log line without its source, timestamp or severity.
- Exposing secrets or personal data that appear in log lines.

## Verification
- Question, time window and timezone are recorded.
- Sources were located and filtered before reading.
- The first occurrence and a correlated timeline are presented.
- Causes are distinguished from consequences.
- Quotes include source, timestamp and severity, with secrets redacted.
- The knowledge-only statement is included.
