---
id: PRG-006
title: Daily operations
type: program
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
---

# Daily operations

## Rhythm

| When | What | Output |
| --- | --- | --- |
| Start of shift | Read the handover, check log source health, review open cases | Work queue in order |
| During shift | Triage the oldest high-priority alerts first | Case notes |
| End of shift | [Shift handover](../templates/shift-handover.md) | Posted in {{SOC_CHANNEL}} |
| Weekly | Tuning review: the five noisiest rules, plus every missed detection | Pull requests |
| Monthly | [Metrics](metrics.md), overdue documents, agent action log review | Report to {{CISO}} |
| Quarterly | Tabletop exercise, access review, MCP and agent recertification | Updated registries |

## Closing an alert

Every closed alert gets one of these results, so that tuning has data to work with:

| Result | Meaning | Follow-up |
| --- | --- | --- |
| True positive | Real malicious activity | Opens a case |
| Benign true positive | The rule was right and the activity was authorized | Consider an exception |
| False positive | The rule was wrong | Tuning request |
| Undetermined | Not enough data to decide | Note which data was missing |

## Sustainable workload

- Watch the number of alerts per analyst per shift, and tune before you hire.
- Nobody is on call two weeks in a row.
- After a SEV1, people rest before they return to the queue.
