---
id: RB-005
title: Investigate a silent log source
type: runbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
reversible: null
---

# Investigate a silent log source

> Finds out why a log source stopped reporting. Treat silence as suspicious until you can explain it.

**Needs:** read access to {{SIEM}} and to the source · **Approval:** none

## Steps

1. Find the time of the last event, and check whether one host or the whole source is quiet.
2. Look for a known cause: a change, an outage, an expired credential, or a full disk.
3. Check the source itself. Is it producing logs that do not arrive, or is it producing nothing?
4. If someone turned logging off and there is no approved change, open [PB-006](../playbooks/people/defense-tampering.md).
5. Fix the cause, and backfill the missing logs if you can.
6. Record the gap, and update `detections/log-sources.yaml` if the source changed.

## Check that it worked

- New events arrive with correct timestamps
- Rules that depend on the source pass a live test
