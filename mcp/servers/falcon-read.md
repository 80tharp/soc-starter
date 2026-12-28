# Falcon MCP server, read-only

**Registry ID:** MCP-007 · **Owner:** {{SOC_LEAD}} · **Vendor or source:** [CrowdStrike/falcon-mcp](https://github.com/CrowdStrike/falcon-mcp), MIT license

This open source server is in **maintenance mode**: it gets security fixes, but no new features. CrowdStrike recommends its [hosted server](crowdstrike-hosted.md). This one still has a use, because it works with an API client and so without a signed-in person. Check that this is still true before you approve it.

## What it is for

Lets an unattended agent look at Falcon detections, hosts, and intelligence.

## Tools

| Tool | What it does | Changes anything? | Approval |
| --- | --- | --- | --- |
| `falcon_search_detections`, `falcon_get_detection_details`, `falcon_aggregate_detections` | Search, read, and count detections | No | None |
| `falcon_search_hosts`, `falcon_get_host_details` | Find a host and its state | No | None |
| `falcon_search_indicators`, `falcon_search_actors`, `falcon_search_reports` | Search CrowdStrike intelligence | No | None |

`falcon_search_ngsiem` is left out on purpose. It needs an API scope that can also write. Add it only if you accept that.

## Access

- **Credential:** an API client used only by this agent, with **read** on Alerts, Hosts, and the Falcon Intelligence scopes. Give it no write scope and no Real Time Response scope. If you have no intelligence subscription, remove `intel` from the modules.
- **Data it can return:** confidential
- **Limits:** the `--read-only` option hides every tool that changes something. The API scopes are the second layer.

## Set up

1. Create the API client in Falcon, and store the ID and secret in {{SECRETS_MANAGER}}.
2. Set `FALCON_CLIENT_ID`, `FALCON_CLIENT_SECRET`, and `FALCON_BASE_URL` for the agent. The base URL depends on your Falcon cloud.
3. Use the entry in [mcp.example.json](../../stacks/elastic-crowdstrike/mcp.example.json). It pins the version. Read the release notes before you change it.
4. Work through the [approval checklist](../approval-checklist.md).

## When it fails

A 403 error usually means that an API scope is missing. Say so, and mark the result as `undetermined`.

## Turn it off

1. Delete the API client in Falcon.
2. Set the status to `suspended` in the registry.
