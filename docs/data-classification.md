# What may go into Git

Git keeps everything forever, and copies it to every laptop that clones it. When you are unsure, leave it out and link to it.

| Data | In the public template | In your private repository | Where it belongs |
| --- | --- | --- | --- |
| Generic templates and structure | Yes | Yes | Here |
| Your playbooks, runbooks, and policies | **No** | Yes | Here |
| Detection rules and exclusions | Generic only | Yes | Here |
| Tool names, team contacts by role | **No** | Yes | Here |
| Personal phone numbers | **No** | **No** | On-call tool |
| Passwords, tokens, keys | **No** | **No** | Secrets manager |
| Case notes and incident reports | **No** | **No** | Case system |
| Logs, packet captures, memory, disk images | **No** | **No** | Evidence store |
| Malware samples, suspicious emails | **No** | **No** | Evidence store |
| Live indicators from a case | **No** | **No** | SIEM or intelligence platform |
| CUI, export-controlled technical data, classified information | **No** | **No** | Only a system approved for it |
| Filled-in audit or assessment results, findings register | **No** | Link only | Risk register |
| Reports marked TLP:RED or TLP:AMBER | **No** | **No** | As the source allows |
| Asset lists, network diagrams, critical systems | **No** | Link only | Asset inventory |
| Open vulnerabilities and red team findings | **No** | Link only | Vulnerability tool |

## What protects you

- `.gitignore` leaves out common evidence and secret files.
- `scripts/validate.py` fails if such a file is committed anyway.
- Gitleaks looks for secrets before each commit and in each pull request.

These catch accidents. They do not recognize a customer's name in a paragraph, so reviewers still have to read.

## If something slipped through

1. Tell the SOC lead now.
2. Rotate the secret, or treat the data as exposed.
3. Then clean the history, and ask everyone to clone again.
