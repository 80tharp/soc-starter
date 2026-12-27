# SIEM, read-only

**Registry ID:** MCP-001 · **Owner:** {{SOC_LEAD}} · **Vendor or source:** _add the link when you choose a server_

The tool names below are examples. Replace them with the real names from the server you choose, here and in the [registry](../registry.yaml).

## What it is for

Lets agents search logs and alerts in {{SIEM}}.

## Tools

| Tool | What it does | Changes anything? | Approval |
| --- | --- | --- | --- |
| `search_events` | Runs a search | No | None |
| `get_alert` | Reads one alert | No | None |

## Access

- **Credential:** a service account with search rights only, on the indexes that the SOC uses
- **Data it can return:** confidential. Logs contain names, addresses, and sometimes secrets by accident.
- **Limits:** 500 rows and 30 days per search. Long searches are cancelled after 60 seconds.

## Set up

1. _Add your steps, and work through the [approval checklist](../approval-checklist.md)_

## When it fails

Say that the search failed and mark the result as `undetermined`. An error is not the same as "no events found".

## Turn it off

1. Revoke the credential in {{SECRETS_MANAGER}}.
2. Set the status to `suspended` in the registry.
