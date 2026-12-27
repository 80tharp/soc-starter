# Git workflow

## Branches and reviews

- `main` is what is in force. It is protected, and every change comes through a pull request.
- Branches are short-lived. Aim to merge within a few days.
- Squash when you merge, so that each change is one entry in the history.
- `.github/CODEOWNERS` decides who reviews which folder. Policies, agents, and MCP need the SOC lead.
- People and agents follow the same path. An agent can open a pull request, but it cannot approve or merge one.

## Releases

Tag `main` every quarter, such as `2027-Q1`. Auditors can then see exactly which policies and playbooks were in force on a given day.

## When to split the repository

Start with one. It keeps links working and gives everyone one place to look. Split a part off when one of these becomes true:

| Sign | Split off |
| --- | --- |
| A pipeline deploys rules to the SIEM with its own credentials | `soc-detections` |
| You write your own MCP servers or agent code | `soc-agents`, with application security checks |
| Some people may see playbooks but not detections | The part they may not see |
| Restricted material, such as insider threat playbooks | `soc-restricted`, with named access |
| Other teams reuse your skills | `soc-skills`, with version tags |

Keep policy, program, and playbooks together for as long as you can.
