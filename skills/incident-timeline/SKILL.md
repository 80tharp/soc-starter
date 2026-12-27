---
name: incident-timeline
description: Builds a chronological, sourced timeline of a security incident from logs, alerts, and case notes. Use when reconstructing what happened, writing an incident report, or preparing a post-incident review.
license: MIT-0
metadata:
  owner: soc-lead
  version: "0.1.0"
---

# Incident timeline

## Rules

- All times are in UTC, written as `2026-01-31 14:05:09Z`. Note the original time zone if you converted it.
- Every row has a source that someone else can open.
- Mark each row as **observed** (a log shows it) or **inferred** (you concluded it).
- Gaps are rows too. Write down when logs are missing.

## Steps

1. Collect events from the case, {{SIEM}}, {{EDR}}, {{IDENTITY_PROVIDER}}, and people's notes.
2. Use the time that the event happened, not the time that it was received.
3. Remove duplicates, and keep the most direct source.
4. Mark the key moments: first attacker activity, first alert, awareness, containment, removal, recovery.
5. Work out the durations between them.
6. List what you cannot explain yet.

## Output

| Time (UTC) | Event | Who or what | Kind | Source |
| --- | --- | --- | --- | --- |
| 2026-01-31 14:05:09Z | Sign-in from a new country | a.example | observed | link |

Then list the durations, the gaps, and the open questions. The full report goes in `templates/incident-report.md` format, stored in {{CASE_SYSTEM}} and not in Git.
