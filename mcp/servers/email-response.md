# Email response

**Registry ID:** MCP-004 · **Owner:** {{SOC_LEAD}} · **Vendor or source:** _add the link when you choose a server_

The tool names below are examples. Replace them with the real names from the server you choose, here and in the [registry](../registry.yaml).

## What it is for

Lets an agent remove phishing messages and add blocks **after a named person approves the exact targets**. It is separate from the read-only servers, so that a mistake while reading cannot change anything.

## Tools

| Tool | What it does | Changes anything? | Approval |
| --- | --- | --- | --- |
| `remove_message` | Moves a message to quarantine in the listed mailboxes | Yes | A named person, every time |
| `block_indicator` | Adds a sender, domain, or link to a block list, with an end date | Yes | A named person, every time |

## Access

- **Credential:** a service account that can quarantine but not permanently delete, and cannot read mailbox content
- **Data it can return:** internal
- **Limits:** the gateway checks for a valid approval that matches the exact targets, and refuses the call without one. 200 mailboxes at most per call.

## Set up

1. _Add your steps, and work through the [approval checklist](../approval-checklist.md)_

## When it fails

Do not try again in a loop. Tell an analyst which targets were done and which were not.

## Turn it off

1. Revoke the credential in {{SECRETS_MANAGER}}.
2. Set the status to `suspended` in the registry.
