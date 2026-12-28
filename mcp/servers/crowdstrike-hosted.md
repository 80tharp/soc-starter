# CrowdStrike hosted MCP server

**Registry ID:** MCP-006 · **Owner:** {{SOC_LEAD}} · **Vendor or source:** CrowdStrike. Read the setup page in your Falcon console, because the public documentation is limited.

## What it is for

Lets an analyst who works with Claude look at Falcon detections, hosts, and intelligence. The analyst signs in with their own account. For an agent that runs without a person, use [falcon-read](falcon-read.md).

## Tools

| Tool | What it does | Changes anything? | Approval |
| --- | --- | --- | --- |
| `search_tools` | Finds the Falcon tools that fit a task | No | None |
| `execute_tool` | Runs any one of them | **Only what the user's role allows** | Ask every time |

Every Falcon action goes through `execute_tool`, so the client cannot tell a read from a change. **The read-only role is the control.** Without it, treat this server as write access.

## Access

- **Credential:** a browser sign-in for each analyst, with the read-only MCP role in Falcon
- **Data it can return:** confidential
- **Limits:** the sign-in expires within a day, so it does not suit scheduled agents

## Set up

1. Ask a Falcon administrator to allow the MCP client and to give the analysts the read-only MCP role.
2. Set `CROWDSTRIKE_MCP_URL` for your Falcon cloud. The default in the example is US-1. Take the address for another cloud from your Falcon console. Check there whether your cloud is supported, because government clouds may not be.
3. Start Claude Code, run `/mcp`, and sign in.
4. Prove that it is read-only: ask for a harmless change, such as a comment on a test detection. It must fail.
5. Work through the [approval checklist](../approval-checklist.md).

## When it fails

Say that Falcon could not be reached, and mark the result as `undetermined`. Do not fall back to a personal API client.

## Turn it off

1. Remove the MCP role or the MCP client in Falcon.
2. Set the status to `suspended` in the registry.
