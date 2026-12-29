---
id: PB-007
title: "Insider data theft"
type: people-playbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
attack: [T1213, T1052.001, T1567.002, T1048]
runbooks: [RB-002, RB-004]
---

# Insider data theft

> Use this when a current or departing member of staff, or a contractor, appears to be taking data they should not. If an outsider is using their account, use [PB-002](account-compromise.md). If you do not know who moved the data, start with [PB-005](data-exposure.md).

**Keep this case small.** Only named people may read it, and it does not go in {{SOC_CHANNEL}}. The person may be innocent, and may be a colleague who can see your tools.

## Decide first

| Question | If yes |
| --- | --- |
| Could the account be compromised instead? | Rule that out first, with [PB-002](account-compromise.md) |
| Is the person leaving within days, or already gone? | Call {{HR_CONTACT}} and {{LEGAL_CONTACT}} today. The time to act is short. |
| Is the data export controlled, or controlled by a government contract? | Call {{EXPORT_CONTACT}} and {{LEGAL_CONTACT}} now. Reporting deadlines may already be running. |
| Does the person hold a security clearance? | Call {{FACILITY_SECURITY_CONTACT}} now. They have their own reporting duties. |
| Does the person administer systems that hold your evidence? | Copy the evidence somewhere they cannot reach before anything else |

## Triage

1. Write down the time you became aware, in UTC.
2. Get written agreement from {{HR_CONTACT}} and {{LEGAL_CONTACT}} on what you may look at, and for how long. Look at nothing beyond that.
3. Compare the activity with the person's job, their team, and their own past 90 days. Large is not the same as unusual.
4. Check the usual ways out: personal cloud storage and email, USB drives, printing, mass repository clones, bulk downloads from design systems, and personal AI tools.
5. Compare with context that {{HR_CONTACT}} can share, such as a resignation date or a change of role.

**It is a false positive if** the data owner confirms a business reason. Ask through {{HR_CONTACT}} or {{LEGAL_CONTACT}}, so that the question does not reach the person.

## Contain

Agree the timing with {{HR_CONTACT}} and {{LEGAL_CONTACT}}. Acting too early warns the person, and acting too late loses the data.

1. Preserve evidence first with [RB-004](../../runbooks/preserve-evidence.md).
2. Remove access to the data at risk.
3. When you are told to, disable all accounts at the same moment with [RB-002](../../runbooks/disable-account.md). Include cloud consoles, source control, remote access, and badges.
4. Collect laptops, phones, drives, and badges. Do not wipe or reissue them.

## Investigate

- What was taken, when, and where did it go?
- Did it leave the country, or reach a person who may not have it?
- Did anyone else help, or was a second account used?
- Did the person leave another way in, such as an API key, a forwarding rule, or a scheduled job?

Record facts, not motives. The SOC does not interview the person or contact a new employer.

## Remove and recover

1. Rotate the secrets that the person knew.
2. Recover the data through {{LEGAL_CONTACT}}, with written confirmation of deletion.
3. Fix the control that let the data out, and look for the same gap elsewhere.

## Tell

| Who | When |
| --- | --- |
| {{HR_CONTACT}} and {{LEGAL_CONTACT}} | Before anything that the person could notice |
| {{FACILITY_SECURITY_CONTACT}} | At once, if the person is cleared or a foreign contact is involved |
| {{EXPORT_CONTACT}} | At once, if export-controlled data may be involved |
| {{CISO}} | When the suspicion is supported by evidence |
| Regulators, customers, law enforcement | {{LEGAL_CONTACT}} decides. See [notification obligations](../../program/notification-obligations.md). |

## Close

1. Confirm that containment held, and that the activity has not come back for 24 hours.
2. Record the result, the root cause, and how the incident was found.
3. For a SEV1 or SEV2, schedule the [post-incident review](../../templates/post-incident-review.md).
4. Open a pull request for anything this playbook got wrong, and for any detection that should have fired.
