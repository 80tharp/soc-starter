# Falcon filters and queries

Falcon has two query languages. Do not mix them.

| | FQL | CQL |
| --- | --- | --- |
| Used for | Filters in the API and MCP search tools | Event search in Falcon |
| Looks like | `status:'new'+severity_name:'High'` | `#event_simpleName=ProcessRollup2 \| head(5)` |

## FQL for detections

`+` means and, `,` means or. Text goes in single quotes, and times are in UTC.

```text
status:'new'+severity_name:['High','Critical']
device.hostname:'WS-EXAMPLE-01'+created_timestamp:>'2026-01-15T00:00:00Z'
agent_id:'<host id>'+product:'epp'
product:'idp'+status:'new'
```

## CQL for events

```text
// Processes on one host
#event_simpleName=ProcessRollup2 aid="<host id>"
| table([@timestamp, ParentBaseFileName, ImageFileName, CommandLine], limit=200)
```

```text
// Children of one process: its TargetProcessId is their ParentProcessId
#event_simpleName=ProcessRollup2 aid="<host id>" ParentProcessId=<TargetProcessId>
| table([@timestamp, ImageFileName, CommandLine])
```

```text
// Hosts that ran the same file
#event_simpleName=ProcessRollup2 SHA256HashData="<sha256>"
| groupBy([ComputerName], function=count())
| sort(_count, order=desc)
```

```text
// Which hosts looked up a domain
#event_simpleName=DnsRequest DomainName=/example\.com$/i
| groupBy([ComputerName, DomainName], function=count())
```

## Traps

- **CQL is not SQL or SPL.** There is no `where`, `stats`, or `| limit`. Bad syntax can turn into a plain text search instead of an error, and then returns nothing. Test the first filter alone, and check that it finds events.
- **Text comparison is exact.** Use `/text/i` to ignore upper and lower case.
- **Process IDs.** `TargetProcessId` is unique to Falcon. `RawProcessId` is the number that Windows shows, and it gets reused.
- **Paths** look like `\Device\HarddiskVolume3\Windows\...`, not `C:\Windows\...`.
- **Retention** depends on the contract. Check how far back events go before you say that something never happened.

The rules in `detections/rules/endpoint/` convert to CQL with `python scripts/convert_detections.py --target falcon`.
