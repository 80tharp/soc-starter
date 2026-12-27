---
id: RB-002
title: Disable an account and end its sessions
type: runbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
reversible: true
---

# Disable an account and end its sessions

> Stops someone from using an account, including through sessions that are already open.

**Needs:** user administrator role in {{IDENTITY_PROVIDER}} · **Approval:** analyst for standard users, incident commander for administrators and service accounts

## Before you start

- [ ] Confirm the exact account. Check for people with similar names.
- [ ] For a service account, ask {{IT_CONTACT}} what depends on it
- [ ] Export recent sign-in logs and the current MFA methods. You will want the "before" state.
- [ ] Make sure that you are not disabling an emergency access account

## Steps in your tool

Do these in order. Disabling an account does not always end its sessions.

1. _Block sign-in in {{IDENTITY_PROVIDER}}_
2. _Revoke all sessions and refresh tokens_
3. _Reset the password_
4. _Remove unknown MFA methods and devices_
5. _Remove unknown app permissions, app passwords, and API keys_
6. _Disable the account anywhere it signs in without {{IDENTITY_PROVIDER}}, such as VPN, cloud consoles, and code hosting_

## Check that it worked

- A new sign-in fails
- No activity appears after the revocation time. Access tokens can keep working until they expire, so check again after an hour.

## Undo

1. Get the approval of the person who leads the case.
2. Verify the owner's identity in person or on a video call.
3. _Enable the account, and enroll MFA again_
