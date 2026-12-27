# Elastic Agent Builder

**Registry ID:** MCP-005 · **Owner:** {{SOC_LEAD}} · **Vendor or source:** [Elastic](https://www.elastic.co/docs/explore-analyze/ai-features/agent-builder/mcp-server), built into Kibana from version 9.3 (preview in 9.2)

## What it is for

Lets agents search logs and alerts in Elastic. It replaces the generic [siem-read](siem-read.md) example when Elastic is your SIEM.

## Tools

| Tool | What it does | Changes anything? | Approval |
| --- | --- | --- | --- |
| `platform_core_execute_esql` | Runs an ES\|QL query | No | None |
| `platform_core_generate_esql` | Drafts an ES\|QL query. Uses the model that is set up in Kibana. | No | None |
| `platform_core_get_document_by_id` | Reads one document | No | None |
| `platform_core_get_index_mapping` | Lists the fields of an index | No | None |
| `platform_core_list_indices` | Lists indices | No | None |
| `security_alerts` | Searches security alerts | No | None |

The same address also offers tools that change things, such as cases, workflows, and detection rules. **The tool list alone does not stop them. The API key does.** Give the key no rights to those features.

## Access

- **Credential:** an API key that can read the SOC's indices and use Agent Builder, and nothing else. Start from [elastic-api-key.example.json](../../stacks/elastic-crowdstrike/elastic-api-key.example.json). It expires after 30 days. Use one key per agent.
- **Data it can return:** confidential. Logs contain names, addresses, and sometimes secrets by accident.
- **Limits:** the agent should set a time range and a `LIMIT` in every query

## Set up

1. Create the key in Kibana, under **Dev Tools**, with `POST /_security/api_key` and the example as the body. Change `space:default` if the SOC uses another space.
2. Store the key in {{SECRETS_MANAGER}}, and set `KIBANA_URL` and `ELASTIC_MCP_API_KEY` for the agent. For another space, the address is `<kibana>/s/<space>/api/agent_builder/mcp`.
3. Turn on the Kibana audit log, so that every tool call is recorded.
4. Prove that the key cannot write: try to index a document and to disable a rule with it. Both must fail.
5. Work through the [approval checklist](../approval-checklist.md).

## When it fails

- An error, or a query that was cut off, is not the same as "no events found". Mark the result as `undetermined`.
- Data in the frozen tier can be left out without a message. Check how far back the searchable data goes before you say that something never happened.

## Turn it off

1. Invalidate the API key in Kibana.
2. Set the status to `suspended` in the registry.
