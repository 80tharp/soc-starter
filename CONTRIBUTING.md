# Contributing

## Making a change

1. Branch from `main`. Name it `<area>/<short-description>`, such as `detections/okta-mfa-reset`.
2. Create new documents with the scaffold, so that the ID and metadata are right:

   ```bash
   python scripts/new.py people-playbook "OAuth consent abuse"
   python scripts/new.py runbook "Revoke OAuth grants"
   python scripts/new.py skill "cloud-log-review"
   ```

3. Run the checks from the [README](README.md#checks).
4. Open a pull request, and keep it to one topic. The code owner for that folder reviews it.

## Conventions

- File names use lowercase words joined with hyphens. Files that start with `_` are templates.
- IDs never change and are never reused. Refer to documents by ID in tickets, because titles change.
- Sigma rule files end in `.yml`. All other YAML ends in `.yaml`.
- Commit messages start with the area: `playbooks: add OAuth consent step to PB-002`.

| Prefix | Document |
| --- | --- |
| `PRG` | Program |
| `POL` | Policy |
| `PB` | Playbook for people |
| `APB` | Playbook for agents |
| `RB` | Runbook |
| `HNT` | Hunt |
| `INT` | Intel |
| `TRN` | Training |
| `AGT` | Agent, in `agents/registry.yaml` |
| `MCP` | MCP server, in `mcp/registry.yaml` |
| `LS` | Log source, in `detections/log-sources.yaml` |

## Changes during an incident

Do not wait for a review to contain a live incident. Act, record it in the case, and open the pull request within one business day. Label it `emergency-change`.
