# Threat intelligence lookup

**Registry ID:** MCP-002 · **Owner:** {{SOC_LEAD}} · **Vendor or source:** _add the link when you choose a server_

The tool names below are examples. Replace them with the real names from the server you choose, here and in the [registry](../registry.yaml).

## What it is for

Lets agents look up indicators in the [approved sources](../../intel/sources.yaml).

## Tools

| Tool | What it does | Changes anything? | Approval |
| --- | --- | --- | --- |
| `lookup_indicator` | Looks up one address, domain, URL, or hash | No | None |

## Access

- **Credential:** an API key with lookup rights only. It must not be able to upload files.
- **Data it can return:** public
- **Limits:** the server rejects private addresses and your own domains, so that they are not sent outside

## Set up

1. _Add your steps, and work through the [approval checklist](../approval-checklist.md)_

## When it fails

Record the indicator as `unknown`, never as `clean`.

## Turn it off

1. Revoke the credential in {{SECRETS_MANAGER}}.
2. Set the status to `suspended` in the registry.
