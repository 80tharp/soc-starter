# ES|QL notes

## Traps

- **Empty fields disappear.** `WHERE user.name != "admin"` also drops every event that has no `user.name`. Write `WHERE user.name != "admin" OR user.name IS NULL`.
- **Types must match.** `event.code` is text, so write `event.code == "4625"`, not `4625`.
- **`LIKE` compares upper and lower case.** Use `TO_LOWER(field) LIKE "*text*"`.
- **Backslashes are doubled** inside quotes: `"*\\\\temp\\\\*"` in `LIKE`, because `LIKE` uses the backslash itself. `ENDS_WITH(field, "\\cmd.exe")` needs only two.
- **Results are cut off.** Without a `LIMIT` you get 1,000 rows, and nothing tells you in the rows that there were more. Count first.
- **Time zones.** Timestamps are UTC.

## Rare processes across the company

```esql
FROM logs-crowdstrike.fdr-*
| WHERE @timestamp > NOW() - 7 days AND event.action == "ProcessRollup2"
| STATS hosts = COUNT_DISTINCT(host.id), runs = COUNT(*), first_seen = MIN(@timestamp) BY process.hash.sha256
| WHERE hosts <= 2
| SORT first_seen DESC
| LIMIT 50
```

## Add the host name to Falcon events

Falcon Data Replicator events mostly carry only the host ID. The integration keeps names in a lookup index.

```esql
FROM logs-crowdstrike.fdr-*
| WHERE @timestamp > NOW() - 1 hour AND event.action == "ProcessRollup2"
| LOOKUP JOIN crowdstrike_lookup.aidmaster ON host.id
| KEEP @timestamp, host.id, crowdstrike.info.host.hostname, process.command_line
| LIMIT 20
```

## Failed, then successful sign-ins in Entra ID

```esql
FROM logs-azure.signinlogs-*
| WHERE @timestamp > NOW() - 24 hours
| STATS failed = COUNT(*) WHERE event.outcome == "failure",
        worked = COUNT(*) WHERE event.outcome == "success",
        users = COUNT_DISTINCT(user.name) BY source.ip
| WHERE failed > 20 AND worked > 0
| SORT failed DESC
| LIMIT 50
```

## Newest event per source

```esql
FROM logs-*
| WHERE @timestamp > NOW() - 7 days
| STATS newest = MAX(@timestamp), events = COUNT(*) BY data_stream.dataset
| SORT newest ASC
```
