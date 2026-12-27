---
id: PRG-005
title: Notification obligations
type: program
status: template
owner: "{{LEGAL_CONTACT}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
---

# Notification obligations

**{{LEGAL_CONTACT}} owns this page.** The rows below are common examples to start the conversation, not legal advice. Confirm which ones apply, the exact trigger, and the current rule.

| Obligation | Example deadline | Clock starts | Applies to us? | Who files |
| --- | --- | --- | --- | --- |
| GDPR, Article 33 | 72 hours, to the supervisory authority | When you become aware of a personal data breach | _Confirm_ | |
| SEC Form 8-K, Item 1.05 | 4 business days | When you determine that the incident is material | _Confirm_ | |
| NIS2 | Early warning in 24 hours, notification in 72 hours, final report in 1 month | When you become aware of a significant incident | _Confirm_ | |
| HIPAA breach rule | Without unreasonable delay, 60 days at most | On discovery | _Confirm_ | |
| US state breach laws | Varies by state | Varies | _Confirm_ | |
| Cyber insurance | Read the policy | Often before you hire outside help | _Confirm_ | |
| Customer contracts | Often 24 to 72 hours | Read each contract | _Confirm_ | |

## What the SOC does

1. Record the time that you became aware, in UTC, in the case. Several clocks depend on it.
2. Call {{LEGAL_CONTACT}} for every SEV1 and SEV2, and for any case that involves personal data. Do this early, even when facts are missing.
3. Write facts in the case, not guesses about law or blame.
4. Leave the decision to notify to legal.
