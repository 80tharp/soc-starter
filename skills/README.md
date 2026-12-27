# Skills

A skill is a folder of reusable know-how that an agent loads when it needs it. The format follows the open [Agent Skills specification](https://agentskills.io/specification), so the same skill works in different agent products.

| Skill | Use it for |
| --- | --- |
| [alert-triage](alert-triage/SKILL.md) | Working an alert from start to recommendation |
| [ioc-enrichment](ioc-enrichment/SKILL.md) | Looking up addresses, domains, URLs, and hashes |
| [incident-timeline](incident-timeline/SKILL.md) | Building a sourced timeline |
| [detection-authoring](detection-authoring/SKILL.md) | Writing and testing a Sigma rule |
| [log-source-check](log-source-check/SKILL.md) | Checking that a log source arrives and is complete, in Elastic |
| [elastic-search](elastic-search/SKILL.md) | Searching logs with ES\|QL |
| [elastic-rule-tuning](elastic-rule-tuning/SKILL.md) | Choosing, deploying, and tuning rules in Elastic |
| [falcon-investigation](falcon-investigation/SKILL.md) | Investigating a CrowdStrike Falcon detection or host |
| [falcon-elastic-pivot](falcon-elastic-pivot/SKILL.md) | Following a host, user, or process between Falcon and Elastic |

## Skill, playbook, or runbook?

- It decides **what** to do about an incident: playbook.
- It gives exact steps for **one task**, for people as well: runbook.
- It teaches an agent **how to think or work** across many incidents: skill.

A skill links to playbooks and runbooks. It does not copy them.

## Layout

```text
skills/
  my-skill/
    SKILL.md        # required: name, description, instructions
    references/     # optional: detail that is loaded only when needed
    scripts/        # optional: code that the agent can run
    assets/         # optional: templates and data
```

`.claude/skills/` holds one link per skill, so that Claude Code finds them. If your agent looks somewhere else, add links there in the same way.

## Write a good skill

1. Create it with `python scripts/new.py skill "my-skill"`. The folder name and `name` must match.
2. In `description`, say what it does **and when to use it**. An agent sees only that line when it chooses.
3. Keep `SKILL.md` under 500 lines, and move detail to `references/`.
4. A skill never grants permission. Access comes from `agents/registry.yaml`.
5. Review a skill from outside like code, because it can carry hidden instructions or scripts. Copy it in at a fixed version.
