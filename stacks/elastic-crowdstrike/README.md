# Elastic and CrowdStrike Falcon

An optional starting point for a SOC that uses Elastic as the SIEM, CrowdStrike Falcon on the endpoints, and Claude as the AI tool.

| File | Purpose |
| --- | --- |
| [logging-targets.yaml](logging-targets.yaml) | What to collect, in which order, how to prove that it works, and what goes wrong |
| [prebuilt-rules.yaml](prebuilt-rules.yaml) | 69 of Elastic's own rules to turn on first, each with a playbook |
| [../../detections/rules/](../../detections/rules/) | Your own rules, which convert to Elastic and Falcon |
| [mcp.example.json](mcp.example.json) | How Claude connects to Elastic and Falcon |
| [claude-settings.example.json](claude-settings.example.json) | Which of those tools Claude may use without asking |
| [elastic-api-key.example.json](elastic-api-key.example.json) | A read-only Elastic key for agents |

Skills: [elastic-search](../../skills/elastic-search/SKILL.md), [elastic-rule-tuning](../../skills/elastic-rule-tuning/SKILL.md), [falcon-investigation](../../skills/falcon-investigation/SKILL.md), [falcon-elastic-pivot](../../skills/falcon-elastic-pivot/SKILL.md), and [log-source-check](../../skills/log-source-check/SKILL.md).

## Ask about the licenses first

These answers change the plan more than anything else here.

| Question | Why it matters |
| --- | --- |
| Do we have Falcon Data Replicator (FDR)? | Without it, Elastic gets Falcon's alerts but not its process, DNS, and network events. Most prebuilt endpoint rules, and the process rules here, then have no data in Elastic. Run those in Falcon instead. |
| How long does Falcon keep events, and can we search them? | Decides what you need to copy to Elastic |
| Which Elastic subscription do we have? | Audit logs, the MCP server, machine learning, and response actions depend on it |
| Which Falcon cloud are we in? | Decides the API address, and whether the hosted MCP server is available |
| Which Falcon modules do we have? | Identity protection, vulnerabilities, and intelligence are separate |
| Which Claude plan do we have? | Decides whether the Compliance API can feed Claude activity into Elastic |

## Which tool does what

- **Falcon** detects and stops things on the machine. Keep its prevention policies as the first line.
- **Elastic** joins Falcon's alerts with identity, email, cloud, and network, and holds your own rules.
- **The case system** holds the decision. Alerts in Falcon and Elastic do not have to be closed in step.

Do not write the same endpoint rule in both. Choose Elastic when the rule needs other data or FDR is available, and Falcon when it does not.

## First week

1. [ ] Read this page, and get the license answers.
2. [ ] Create separate Falcon API clients: one for Elastic to collect data (read only), one for agents (read only), and one for response. Never share one.
3. [ ] Connect the sources in step 1 of [logging-targets.yaml](logging-targets.yaml), and do each `prove_it` test.
4. [ ] Update the status of each source in [log-sources.yaml](../../detections/log-sources.yaml).
5. [ ] Install Elastic's prebuilt rules, and turn on **CrowdStrike External Alerts** first.
6. [ ] Turn on the rules in [prebuilt-rules.yaml](prebuilt-rules.yaml) for the sources that you have, without notifications.
7. [ ] Set an alert for each log source that goes quiet. The query is in [elastic-search](../../skills/elastic-search/references/esql-notes.md#newest-event-per-source).

## First month

1. [ ] Connect the sources in step 2, and convert your own rules with `python scripts/convert_detections.py`.
2. [ ] Run every converted query on real data before you make it a rule. They are tested against sample events only.
3. [ ] After two weeks, decide on each rule: alert, tune, or turn off.
4. [ ] Fill in the tool steps in [RB-001](../../runbooks/isolate-endpoint.md) and [RB-004](../../runbooks/preserve-evidence.md) with your own console, and practice them on a test machine.

After the first set, look at the prebuilt rules with the tag `Profile: Recommended`, and add them by risk. Do not turn on all of them at once.

## Connect Claude

1. Approve the servers with the [checklist](../../mcp/approval-checklist.md): [Elastic](../../mcp/servers/elastic-agent-builder.md), then one for Falcon.

   | For | Use |
   | --- | --- |
   | An analyst who works with Claude | [CrowdStrike hosted server](../../mcp/servers/crowdstrike-hosted.md). Each person signs in, and Falcon's own role limits them. |
   | An agent that runs without a person | [Falcon MCP server, read-only](../../mcp/servers/falcon-read.md). It is in maintenance mode, so check its state first. |

2. Copy the approved entries from `mcp.example.json` to `.mcp.json` in the root folder. The checks fail if a server there is not approved.
3. Copy `claude-settings.example.json` to `.claude/settings.json`. For an agent that runs without a person, use the permission mode `dontAsk`, so that everything not on the list is refused.
4. If you manage Claude Code centrally, also restrict which MCP servers people can add, with `allowedMcpServers` and `allowManagedMcpServersOnly` in the managed settings.
5. Add the server to an agent in the [agent registry](../../agents/registry.yaml), and start in shadow mode.

The permission list is for convenience and good habits. **The real limits are the Elastic API key, the Falcon role, and the Falcon API scopes.** Test that each of them refuses a change.

### Let Claude respond?

Not at first. When you are ready, isolate hosts through your runbook, with a person who approves each one. Elastic can isolate Falcon hosts through its CrowdStrike connector, if your subscription includes it. Neither MCP server here is set up to do that.

## Skills from the vendors

Elastic publishes [agent skills](https://github.com/elastic/agent-skills) for alert triage, threat hunting, and rule management. They are a technical preview. If you want them, read them like code, copy them in at a fixed commit, and check which of their actions change something.

## If you use other tools

Delete:

- this folder
- the skills `elastic-search`, `elastic-rule-tuning`, `falcon-investigation`, `falcon-elastic-pivot`, and `log-source-check`, with their links in `.claude/skills/` and their rows in `skills/README.md`
- `MCP-005` to `MCP-007` in `mcp/registry.yaml`, and their pages in `mcp/servers/`
- `detections/rules/platform/`, with its tests and catalog entries
- `scripts/convert_detections.py`, `detections/pipelines/`, its test in `tests/`, its two packages in `requirements.txt`, and its line in `.github/workflows/validate.yml`

Then run `python scripts/validate.py`, which finds links that you missed.
