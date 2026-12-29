---
id: PB-005
title: Data theft or exposure
type: people-playbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
attack: [T1041, T1048, T1567, T1530]
runbooks: [RB-002, RB-003, RB-004]
---

# Data theft or exposure

> Use this when data may have left {{ORG_NAME}} or become visible to people who should not see it. That includes accidents, such as a public storage bucket. When a staff member is the suspect, use [PB-007](insider-data-theft.md).

## Decide first

| Question | If yes |
| --- | --- |
| Is the data still exposed right now? | Close the exposure first. Record how it was configured before you change it. |
| Does it include personal, health, or payment data? | Call {{LEGAL_CONTACT}} and {{PRIVACY_CONTACT}} now. Deadlines may already be running. |
| Is it export controlled, or controlled by a government contract? | Call {{LEGAL_CONTACT}} and {{EXPORT_CONTACT}} now. Deadlines may already be running. |
| Is a staff member the suspect? | Limit the case to named people, and call {{HR_CONTACT}} and {{LEGAL_CONTACT}} before you do anything visible |

## Triage

1. Write down the time you became aware, in UTC.
2. Identify the data: what kind, whose, how much, and how sensitive.
3. Check access logs for who actually reached it. "Could have been accessed" and "was accessed" are different findings.

**It is a false positive if** the transfer was an approved business process to an approved destination. Get that confirmed by the data owner, not by the person who sent it.

## Contain

1. Remove public access, or revoke the share link.
2. Block the destination with [RB-003](../../runbooks/block-indicator.md).
3. Disable the account or key that was used with [RB-002](../../runbooks/disable-account.md).
4. Rotate any secrets that were in the exposed data.

## Investigate

- When did the exposure start and end?
- How was the data moved, and by whom?
- Has it appeared anywhere else, such as a leak site or a public code repository?

Keep evidence with [RB-004](../../runbooks/preserve-evidence.md). This type of case often reaches lawyers.

## Remove and recover

1. Ask the recipient for written confirmation of deletion, through {{LEGAL_CONTACT}}.
2. Fix the control that failed, and search for the same mistake elsewhere.

## Tell

| Who | When |
| --- | --- |
| {{LEGAL_CONTACT}} and {{PRIVACY_CONTACT}} | At once, for any personal data |
| Data owner | During triage |
| {{COMMS_CONTACT}} | When it may become public |

## Close

1. Confirm that containment held, and that the activity has not come back for 24 hours.
2. Record the result, the root cause, and how the incident was found.
3. For a SEV1 or SEV2, schedule the [post-incident review](../../templates/post-incident-review.md).
4. Open a pull request for anything this playbook got wrong, and for any detection that should have fired.
