# Playbooks

A playbook covers one type of incident from first alert to closure. It holds the decisions. The exact clicks and commands live in [runbooks](../runbooks/README.md).

## People and agents

The two folders work as pairs.

- **[people/](people/)** holds the playbook that the SOC follows. A person owns it and is accountable for the result. It has to work when every agent is switched off.
- **[agents/](agents/)** holds a contract for the part that an agent may do. Each one names its parent playbook, its inputs, its allowed actions, its output format, and the points where it must stop and hand over.

| Incident | For people | For agents |
| --- | --- | --- |
| Phishing | [PB-001](people/phishing.md) | [APB-001](agents/phishing-triage.md) |
| Account compromise | [PB-002](people/account-compromise.md) | |
| Malware on an endpoint | [PB-003](people/endpoint-malware.md) | [APB-002](agents/endpoint-alert-triage.md) |
| Ransomware | [PB-004](people/ransomware.md) | None on purpose. People lead this one. |
| Data theft or exposure | [PB-005](people/data-exposure.md) | |
| Logging or security tools tampered with | [PB-006](people/defense-tampering.md) | |
| Insider data theft | [PB-007](people/insider-data-theft.md) | None on purpose. Few people may read these cases. |
| Attack on a fielded product | [PB-008](people/attack-on-a-fielded-product.md) | None on purpose. Safety decisions belong to people. |

## Add one

```bash
python scripts/new.py people-playbook "OAuth consent abuse"
python scripts/new.py agent-playbook "OAuth consent triage" --parent PB-009
```

Write the people playbook first and use it in a real case or an exercise. Hand steps to an agent only once you know what good looks like.
