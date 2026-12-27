---
id: TRN-002
title: Ransomware tabletop exercise
type: training
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 365
classification: internal
---

# Ransomware tabletop exercise

**Time:** 90 minutes · **People:** {{SOC_LEAD}}, an analyst, {{IT_CONTACT}}, {{CISO}}, {{LEGAL_CONTACT}}, {{COMMS_CONTACT}} · **Tests:** [PB-004](../playbooks/people/ransomware.md)

## Rules

- There are no trick questions, and nobody is graded.
- Say what you would really do with today's tools and staff.
- One person writes down every "I don't know" and "I assume". Those are your results.

## Scenes

| Time | What the group hears | Ask |
| --- | --- | --- |
| 0:05 | Saturday, 02:40. An alert says that shadow copies were deleted on a file server. | Who sees this, and how fast? What may they do alone? |
| 0:20 | 02:55. Three more servers show the same thing. The account belongs to a backup service. | What do you isolate? What breaks if you disable the account? |
| 0:35 | 03:30. Email and chat are down. A ransom note has appeared. | How do you reach each other? Where is your copy of the playbook? |
| 0:50 | 06:00. The attacker says that they have customer data, and sends 20 real records. | Who needs to know? Which clocks have started? |
| 1:05 | 09:00. A reporter calls. Staff are posting online. | Who speaks, and what do they say? |
| 1:15 | 11:00. The backups from the last 9 days cannot be trusted. | What do you restore first, and who decides? |

## Afterwards

- [ ] Write down the three biggest gaps, each with an owner and a date
- [ ] Update PB-004 and the [contacts](../program/roles.md#contacts)
- [ ] Book the next exercise
