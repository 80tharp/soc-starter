# Program

Why the SOC exists, who does what, and how it is measured.

| Document | Fill in |
| --- | --- |
| [charter.md](charter.md) | First. Everything else rests on this mandate. |
| [roadmap.md](roadmap.md) | First. Your plan for the first 90 days. |
| [severity.md](severity.md) | Early. Playbooks and agents use these levels. |
| [roles.md](roles.md) | Early. Who decides and who acts. |
| [notification-obligations.md](notification-obligations.md) | Early, with legal. Some deadlines are measured in hours. |
| [operations.md](operations.md) | Once people are on shift. |
| [metrics.md](metrics.md) | Once alerts are flowing. |

The program is organized around the six functions of [NIST CSF 2.0](https://www.nist.gov/cyberframework), and incident response follows [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), which maps to the same functions.

| CSF function | Where it lives here |
| --- | --- |
| Govern | `program/`, `policies/` |
| Identify | `intel/`, `detections/log-sources.yaml` |
| Protect | `policies/`, `training/`, `mcp/`, `agents/` |
| Detect | `detections/`, `hunts/` |
| Respond | `playbooks/`, `runbooks/`, `templates/` |
| Recover | Recovery steps in each playbook, `templates/post-incident-review.md` |
