---
id: PB-006
title: Logging or security tools tampered with
type: people-playbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
attack: [T1685, T1685.001, T1685.002, T1685.005]
runbooks: [RB-001, RB-002, RB-004]
---

# Logging or security tools tampered with

> Use this when logs are cleared, logging is turned off, or a security agent is stopped or removed. Attackers do this just before or just after something worse, so look on both sides of it.

## Decide first

| Question | If yes |
| --- | --- |
| Did it happen on more than one system? | SEV2 or higher |
| Is it a cloud audit trail or a domain controller? | SEV2 or higher |
| Is there an approved change for this exact system and time? | Confirm with the person who made the change, then close as benign |

## Triage

1. Identify the account, the process, and the source address.
2. Look at the hour before and the hour after, using sources that the attacker could not have changed: {{SIEM}}, network logs, {{IDENTITY_PROVIDER}}.
3. Check whether logging is working again now.

**It is a false positive if** a known administrator did it as part of a recorded change.

## Contain

1. Turn logging or the security agent back on.
2. If the account is not explained, follow [RB-002](../../runbooks/disable-account.md).
3. If the host is not explained, follow [RB-001](../../runbooks/isolate-endpoint.md).

## Investigate

- What was the attacker hiding? Rebuild the gap from other sources.
- Which rights allowed this, and who else has them?
- Did the same account touch other systems?

Move to the playbook that fits what you find, and link the two cases.

## Remove and recover

1. Remove the right to change logging from accounts that do not need it.
2. Record the gap in the timeline. Later findings have to say that data is missing for that period.

## Close

1. Confirm that containment held, and that the activity has not come back for 24 hours.
2. Record the result, the root cause, and how the incident was found.
3. For a SEV1 or SEV2, schedule the [post-incident review](../../templates/post-incident-review.md).
4. Open a pull request for anything this playbook got wrong, and for any detection that should have fired.
