# MCP servers

[Model Context Protocol](https://modelcontextprotocol.io) (MCP) servers give agents their tools. Each one is a path from a language model into your security data, so treat it like a new privileged integration.

| File | Purpose |
| --- | --- |
| [registry.yaml](registry.yaml) | Every server, its status, access, allowed tools, and owner |
| [approval-checklist.md](approval-checklist.md) | What to check before a server is approved |
| [servers/](servers/_template.md) | One page per server: setup, tools, failure behavior |
| [mcp.example.json](mcp.example.json) | Example client configuration without secrets. There is one for Elastic and CrowdStrike in [stacks/](../stacks/elastic-crowdstrike/README.md). |

## Rules

1. **Not in the registry, not in use.** The checks fail if a project `.mcp.json` names a server that is not `approved`.
2. **Start read-only.** Enforce it with the credential, not only with the tool list.
3. **Keep reading and acting apart.** Use separate servers or credentials for looking things up and for changing things.
4. **One identity per agent and server.** Never reuse a person's token.
5. **No secrets in files.** Refer to an environment variable that {{SECRETS_MANAGER}} fills in.
6. **Pin the version.** Review the tool descriptions again when they change, because an agent reads them as instructions.
7. **Treat results as untrusted.** A log line that a tool returns can contain an attacker's text.
8. **Watch the combination.** An agent that reads untrusted content, holds sensitive data, and can send data out can be tricked into leaking it. Remove one of the three.
9. **Log every call** to {{SIEM}}, with the agent, tool, parameters, and result status.

Based on the [MCP security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices) and the [OWASP MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html).

## Add a server

1. Copy `servers/_template.md` and fill it in.
2. Add the server to the registry with status `proposed`.
3. Work through the [approval checklist](approval-checklist.md) in the pull request.
4. After approval, set the status to `approved`, and add the server to the agents that need it.
