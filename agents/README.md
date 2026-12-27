# Agents

This folder says which AI agents exist and what each one may do. It is written for any agent platform.

| File | Purpose |
| --- | --- |
| [registry.yaml](registry.yaml) | One entry per agent: owner, tier, actions, MCP servers, skills |
| [action-catalog.yaml](action-catalog.yaml) | Every action an agent could take, and the approval it needs |
| [evals/](evals/README.md) | Test cases that an agent must pass |
| [../playbooks/agents/](../playbooks/README.md) | What each agent does, step by step |
| [../AGENTS.md](../AGENTS.md) | Safety rules that every agent reads |

## Autonomy tiers

| Tier | The agent may | Example | To move up from here |
| --- | --- | --- | --- |
| **A0** Observe | Read and search | Look up an address | Correct, sourced answers in testing |
| **A1** Recommend | Also write case notes and recommend a result | Suggest "false positive" with evidence | 30 days of agreement with analysts at your target, and no missed true positive |
| **A2** Act with approval | Also carry out an action after a named person approves that exact action | Remove a phishing email | 90 days with no harmful action, plus approval from {{CISO}} |
| **A3** Act within limits | Also carry out actions marked `autonomous_ok`, within the limits written in its entry | Close known-benign alerts from one rule | Reviewed every quarter |

Start every agent at A0 or A1. Lower the tier after any harmful action or unexplained change in behavior.

## The file is not the control

The registry records what you decided. The enforcement has to happen in the systems around the agent: its own identity, narrow permissions, a tool allowlist in the client or gateway, and approvals that the agent cannot give itself. Compare the registry with the real permissions every quarter.

## Add an agent

1. Write the people playbook first, if there is none.
2. Create the agent playbook: `python scripts/new.py agent-playbook "Title" --parent PB-001`.
3. Add the agent to the registry with status `proposed`.
4. Write at least 10 evaluation cases. Include missing data, a real attack that looks harmless, and a prompt injection.
5. Run it in `shadow`, where analysts work the same alerts without seeing its answer.
6. Compare the results, then ask the owner to approve `active`.
