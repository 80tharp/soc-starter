---
id: PRG-004
title: Roles and responsibilities
type: program
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
---

# Roles and responsibilities

In a small team one person holds several roles. Keep one rule: during a SEV1 or SEV2, the incident commander does not also do the hands-on investigation.

| Role | Responsible for |
| --- | --- |
| SOC lead | Program, staffing, priorities, this repository |
| Incident commander | Decisions, coordination, and the timeline during an incident |
| Analyst | Triage, investigation, containment |
| Detection engineer | Rules, tests, log coverage |
| Threat hunter | Hypothesis-driven searches |
| Agent owner | One named person per AI agent, accountable for what it does |

## Who does what in an incident

R does the work, A is accountable, C is consulted, I is informed.

| Activity | Analyst | Incident commander | SOC lead | {{CISO}} | {{IT_CONTACT}} | {{LEGAL_CONTACT}} | {{COMMS_CONTACT}} |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Triage and set severity | R | A | I | | | | |
| Contain | R | A | I | I | C | | |
| Shut down a business service | C | R | C | A | R | C | I |
| Preserve evidence | R | A | | | C | C | |
| Notify a regulator or customers | | C | C | A | | R | C |
| Public statement | | C | I | A | | C | R |
| Remove and recover | C | A | I | I | R | | |
| Post-incident review | C | R | A | I | C | C | |

## Contacts

| Who | How |
| --- | --- |
| On-call analyst | {{SOC_PHONE}} |
| SOC mailbox | {{SOC_EMAIL}} |
| SOC chat | {{SOC_CHANNEL}} |
| When email, chat, or SSO is down | {{OUT_OF_BAND_CHANNEL}} |
| Outside help | {{IR_RETAINER}} |

Keep a printed or offline copy of this page. Ransomware can take the repository down too.
