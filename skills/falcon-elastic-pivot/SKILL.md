---
name: falcon-elastic-pivot
description: Follows a host, user, process, or file between CrowdStrike Falcon and Elastic. Use when an investigation has data in both, when an identifier from one tool finds nothing in the other, or when building one timeline from Falcon and Elastic.
license: MIT-0
metadata:
  owner: soc-lead
  version: "0.1.0"
---

# Move between Falcon and Elastic

Falcon shows what happened on the machine. Elastic shows identity, email, cloud, and network around it. Most cases need both.

## Same thing, different names

| What | Falcon detection | Falcon event (CQL) | Elastic, Falcon alert | Elastic, FDR event |
| --- | --- | --- | --- | --- |
| Host | `agent_id` | `aid` | `host.id` | `host.id` |
| Host name | `device.hostname` | `ComputerName` | `host.name` | Join, see below |
| Process | `process_id` | `TargetProcessId` | `process.entity_id` | `process.entity_id` |
| Command line | `cmdline` | `CommandLine` | `process.command_line` | `process.command_line` |
| Program | `filepath` | `ImageFileName` | `process.executable` | `process.executable` |
| Parent program | `parent_details` | `ParentBaseFileName` | `process.parent.executable` | `process.parent.name` |
| Event type | | `#event_simpleName` | | `event.action` |
| Detection | `composite_id` | | `crowdstrike.alert.composite_id` | |
| Link to the console | `falcon_host_link` | | `crowdstrike.alert.falcon_host_link` | |

Your integration version can differ. Check the mapping once, and correct this table.

## Steps

1. **Start with the host ID**, not the host name. Names get reused, and most FDR events in Elastic have no name.
2. **Get the user from two sides.** Falcon events know the Windows SID. Find the account name that belongs to it with the join below, and then search identity and email logs for the sign-in name.
3. **Search one hour before and after** in Elastic: sign-ins, mailbox changes, cloud calls, and VPN sessions for that user and address.
4. **Go back to Falcon** with what you found, such as a second host or address.
5. **Build one timeline** in UTC with the `incident-timeline` skill, and name the source of each line.

```esql
FROM logs-azure.signinlogs-*, logs-o365.audit-*, logs-okta.system-*
| WHERE @timestamp >= "2026-01-15T08:00:00Z" AND @timestamp < "2026-01-15T10:00:00Z"
| WHERE TO_LOWER(user.name) == "a.example" OR TO_LOWER(user.email) == "a.example@corp.example"
| KEEP @timestamp, data_stream.dataset, event.action, event.outcome, source.ip
| SORT @timestamp
| LIMIT 200
```

ES|QL gives an error when none of the indices has a field, such as `user.email`. Remove that field, or look up the right name in the mapping.

FDR events carry the Windows SID in `user.id`. The integration keeps the account names in a second lookup index:

```esql
FROM logs-crowdstrike.fdr-*
| WHERE @timestamp > NOW() - 24 hours AND event.action == "ProcessRollup2"
| LOOKUP JOIN crowdstrike_lookup.aidmaster ON host.id
| EVAL host_user_key = CONCAT(host.id, "::", user.id)
| LOOKUP JOIN crowdstrike_lookup.userinfo ON host_user_key
| KEEP @timestamp, crowdstrike.info.host.hostname, crowdstrike.info.user.name, process.command_line
| LIMIT 20
```

## When the two disagree

- **In Falcon but not in Elastic:** FDR may be delayed, filtered, or not licensed. Falcon is the original.
- **In Elastic but not in Falcon:** Elastic may keep data longer.
- **Different times:** compare the time of the event, not the time of arrival.
- **An alert is closed in one and open in the other:** the status does not have to be in step. The case system decides.

## Output

One timeline with the source of every line, the identifiers that you matched, and the gaps on each side.
