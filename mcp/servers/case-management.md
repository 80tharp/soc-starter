# Case management

**Registry ID:** MCP-003 · **Owner:** {{SOC_LEAD}} · **Vendor or source:** _add the link when you choose a server_

The tool names below are examples. Replace them with the real names from the server you choose, here and in the [registry](../registry.yaml).

## What it is for

Lets agents read a case in {{CASE_SYSTEM}} and add notes to it.

## Tools

| Tool | What it does | Changes anything? | Approval |
| --- | --- | --- | --- |
| `get_case` | Reads one case | No | None |
| `add_note` | Adds a note, marked as written by an agent | Yes | None |

## Access

- **Credential:** a service account that can add notes, but cannot edit, close, or delete
- **Data it can return:** confidential. Leave out restricted cases, such as insider investigations.
- **Limits:** only the case that the agent is assigned to

## Set up

1. _Add your steps, and work through the [approval checklist](../approval-checklist.md)_

## When it fails

Return the full output to the platform, so that the work is not lost, and tell an analyst.

## Turn it off

1. Revoke the credential in {{SECRETS_MANAGER}}.
2. Set the status to `suspended` in the registry.
