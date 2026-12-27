---
id: PB-002
title: Account compromise
type: people-playbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
attack: [T1078, T1078.004, T1110.003, T1621, T1539, T1528, T1098, T1114.003]
runbooks: [RB-002, RB-003, RB-004]
---

# Account compromise

> Use this when someone other than the owner may be using an account, including service accounts and API keys.

## Decide first

| Question | If yes |
| --- | --- |
| Is it an administrator, or does it have cloud or domain control? | SEV1. Name an incident commander and contain now. |
| Is the session active right now? | Contain first and investigate second |
| Is it a service account? | Ask {{IT_CONTACT}} what will break before you disable it. Rotate the credential if you can. |

## Triage

1. Pull 30 days of sign-ins for the account from {{IDENTITY_PROVIDER}}.
2. Look for new countries, devices, or networks, repeated MFA prompts, and sign-ins without MFA.
3. Call the owner on a known number and ask if it was them. Do not use email or chat, because the attacker may be reading it.

**It is a false positive if** the owner confirms the exact time, place, and device, and nothing changed on the account afterwards.

## Contain

Follow [RB-002](../../runbooks/disable-account.md). A password reset alone is not enough, because stolen sessions and tokens can outlive it.

1. Disable the account or block sign-in.
2. Revoke all sessions and refresh tokens.
3. Remove MFA methods that the owner does not recognize.
4. Remove app permissions and API keys created since the first suspicious sign-in.

## Investigate

- What was the first suspicious sign-in, and how did the attacker get in?
- What did the account read, download, send, or change?
- Did the attacker create persistence: mailbox rules, new accounts, new MFA methods, app registrations, role changes?
- Which other accounts signed in from the same address or device?

## Remove and recover

1. Undo every change the attacker made.
2. Reset the password, and enroll phishing-resistant MFA in person or on a verified video call.
3. Turn the account back on, and watch it closely for 14 days.

## Tell

| Who | When |
| --- | --- |
| Account owner and their manager | After containment, by phone. For a suspected insider, talk to {{HR_CONTACT}} first. |
| {{CISO}} | At once, for a privileged account |
| {{LEGAL_CONTACT}} | When the account could reach personal or confidential data |

## Close

1. Confirm that containment held, and that the activity has not come back for 24 hours.
2. Record the result, the root cause, and how the incident was found.
3. For a SEV1 or SEV2, schedule the [post-incident review](../../templates/post-incident-review.md).
4. Open a pull request for anything this playbook got wrong, and for any detection that should have fired.
