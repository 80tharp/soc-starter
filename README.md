# SOC starter

A placeholder repository for standing up a security operations center (SOC). It holds the structure, templates, and checks. You copy it into your company's private Git, then fill in the real content there.

**This public copy must never contain company data.** Everything here is generic, and every value you need to supply is a placeholder in double braces.

## Start here

1. Copy this repo into a private one by following [GETTING-STARTED.md](GETTING-STARTED.md). Do not fork it, because [a fork of a public repository is itself public](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks).
2. Fill in the placeholders with `python scripts/placeholders.py fill`.
3. If you are new to the company, find out what is true first. [docs/audit-map.md](docs/audit-map.md) shows which file each answer goes into.
4. Work through the first-90-days list in [program/roadmap.md](program/roadmap.md).
5. If you use Elastic or CrowdStrike Falcon, follow [stacks/elastic-crowdstrike](stacks/elastic-crowdstrike/README.md). If not, delete that folder and what it lists under "If you use other tools".

## What goes where

| Folder | Question it answers | Main reader |
| --- | --- | --- |
| [program/](program/README.md) | Why does the SOC exist, who does what, and how is it measured? | Leadership, SOC lead |
| [policies/](policies/README.md) | What must be true? | Everyone, auditors |
| [playbooks/people/](playbooks/README.md) | This type of incident happened. What decisions do we make, in what order? | Analysts, incident commander |
| [playbooks/agents/](playbooks/README.md) | Which part of that playbook may an AI agent do, and where must it stop? | Agents, agent owners |
| [runbooks/](runbooks/README.md) | How exactly do I perform this one task? | Analysts, agents |
| [agents/](agents/README.md) | Which agents exist, and what may each one do? | Agent owners, SOC lead |
| [skills/](skills/README.md) | What reusable know-how can an agent load? | Agents, skill authors |
| [mcp/](mcp/README.md) | Which tools can agents connect to, and who approved them? | Agent owners, security engineering |
| [detections/](detections/README.md) | What do we alert on, and is it tested? | Detection engineers |
| [stacks/](stacks/README.md) | How do we set this up with the products we chose? | Detection engineers, security engineering |
| [hunts/](hunts/README.md) | What did we go looking for, and what did we learn? | Threat hunters |
| [intel/](intel/README.md) | Which threats matter to us? | Intel, detection engineers |
| [templates/](templates/README.md) | What does a good report look like? | Analysts, incident commander |
| [training/](training/README.md) | How do people get ready? | New starters, SOC lead |
| [docs/](docs/README.md) | How does this repo work? | Contributors |

The layers point downward: a **policy** says what must be true, a **playbook** decides what to do, a **runbook** says how to do it, and a **skill** teaches an agent how to do it.

## Rules that keep it organized

- **Every alert has a playbook.** Each detection rule is listed in `detections/catalog.yaml` with the playbook that handles it.
- **Every agent playbook has a human parent.** Agents take on named steps of a playbook that people own.
- **Agents get only what is registered.** Agents, their actions, and their MCP servers are listed in registries, and the checks fail when something is not registered.
- **Every document has an owner and a review date.** The checks report approved documents that are overdue.
- **Evidence and secrets never go in Git.** See [docs/data-classification.md](docs/data-classification.md).

## Checks

```bash
python -m pip install -r requirements.txt
python scripts/validate.py        # structure, metadata, links, registries
python scripts/test_detections.py # every rule against sample events
python scripts/convert_detections.py --check # rules still convert to Elastic and Falcon
python -m pytest -q               # the check scripts themselves
```

The same checks run on every pull request.

## License

[MIT No Attribution](LICENSE), so you can copy it into a private repository without carrying a notice. ATT&CK data has its own terms, in [NOTICE.md](NOTICE.md).
