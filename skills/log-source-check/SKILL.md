---
name: log-source-check
description: Checks whether a log source arrives in Elastic, is complete, and can support its detection rules. Use when onboarding a log source, before turning on a rule, when a source goes quiet, or when a search returns nothing unexpectedly.
license: MIT-0
metadata:
  owner: soc-lead
  version: "0.1.0"
---

# Check a log source in Elastic

A rule on missing data looks exactly like a quiet day.

## Steps

1. **Find the target** in `stacks/elastic-crowdstrike/logging-targets.yaml`: the integration, the data stream, how to test it, and what to watch out for.
2. **Is it arriving?** Find the newest event, and compare it with `silent_after` in `detections/log-sources.yaml`.
3. **Is it on time?** Compare the time of the event with the time it was stored.
4. **Is it complete?** Compare the number of hosts, accounts, or regions with what should be there. Ten of 400 servers is not "active".
5. **Are the fields filled in?** Check the fields that the rules read. Look at the queries in `build/queries/elastic/` after you run `scripts/convert_detections.py`.
6. **Prove it.** Ask a person to do the harmless test in `prove_it`, and find that event.
7. **Report.** Suggest the new status in a pull request. If the source went quiet, follow `runbooks/silent-log-source.md`.

## Newest event and delay

```esql
FROM logs-crowdstrike.fdr-*
| WHERE @timestamp > NOW() - 24 hours
| EVAL delay_minutes = DATE_DIFF("minutes", @timestamp, event.ingested)
| STATS newest = MAX(@timestamp), events = COUNT(*), hosts = COUNT_DISTINCT(host.id),
        typical_delay = MEDIAN(delay_minutes), slow_delay = PERCENTILE(delay_minutes, 95)
```

If `event.ingested` is missing, say that the delay is unknown.

## Are the fields filled in?

```esql
FROM logs-crowdstrike.fdr-*
| WHERE @timestamp > NOW() - 24 hours AND event.action == "ProcessRollup2"
| STATS events = COUNT(*),
        command_line = COUNT(process.command_line),
        parent = COUNT(process.parent.name),
        host_name = COUNT(host.name)
```

`COUNT(field)` counts only events that have the field. A low number means that rules on that field cannot match.

## Output

| Check | Result |
| --- | --- |
| Newest event | Time, and whether it is within `silent_after` |
| Coverage | Found and expected |
| Delay | Typical and slowest 5 percent |
| Fields | Fields that rules need and that are often empty |
| Test event | Found, not found, or not done |
| Verdict | `active`, `onboarding`, or `broken`, with the reason |
