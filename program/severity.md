---
id: PRG-003
title: Severity levels
type: program
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
---

# Severity levels

Pick the highest level where any statement is true. When you are between two levels, choose the higher one and lower it later.

| Level | Any of these is true | Acknowledge | Update stakeholders | Who leads |
| --- | --- | --- | --- | --- |
| **SEV1** Critical | Business stopped, ransomware spreading, confirmed large theft of sensitive data, attacker has domain or cloud admin, a product in the field or its control system is in someone else's hands | 15 minutes | Every hour | Incident commander, {{CISO}} informed at once |
| **SEV2** High | Confirmed compromise of a server or privileged account, sensitive data probably exposed, active attacker | 30 minutes | Every 4 hours | Incident commander |
| **SEV3** Medium | One endpoint or standard account compromised and contained | 4 hours | Daily | Analyst |
| **SEV4** Low | Suspicious activity with no confirmed impact, policy violation | 1 business day | On closure | Analyst or agent |

The times are starting points. Set ones that your staffing in {{SOC_HOURS}} can meet.

## Raise the severity when

- The affected person is an executive, an administrator, or in finance
- The system is on the critical systems list
- More than one host or account shows the same activity
- The activity continues after containment

## Alert priority and incident severity are different

A detection rule's `level` says how worried to be before anyone looks. Severity is what a person decides after looking. A `high` alert often ends as SEV4 or as a false positive.
