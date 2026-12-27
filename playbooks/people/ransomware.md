---
id: PB-004
title: Ransomware
type: people-playbook
status: template
owner: "{{CISO}}"
last_reviewed: null
review_cycle_days: 90
classification: internal
attack: [T1486, T1490, T1021.001, T1567]
runbooks: [RB-001, RB-002, RB-004]
---

# Ransomware

> Use this when files are being encrypted, a ransom note appears, or backups are being deleted. This is always SEV1.

**Keep an offline copy of this page.** Assume that email, chat, SSO, and this repository are unavailable or being watched. Move to {{OUT_OF_BAND_CHANNEL}}.

## First 15 minutes

1. Name an incident commander and a note taker.
2. Isolate affected machines with [RB-001](../../runbooks/isolate-endpoint.md). If that is too slow, disconnect whole network segments. Do not switch machines off unless you cannot stop the encryption any other way.
3. Take backups offline, and confirm that nobody can delete them.
4. Disable the accounts that the attacker is using with [RB-002](../../runbooks/disable-account.md), starting with administrators.

## First hour

1. Call {{CISO}}, {{LEGAL_CONTACT}}, and {{IR_RETAINER}}. Check the insurance terms before you hire anyone else.
2. Work out how far it has spread: which machines, which accounts, which sites.
3. Block remote access from outside, except for the response team.
4. Save the ransom note, one encrypted file, and logs with [RB-004](../../runbooks/preserve-evidence.md).
5. Set a time for updates and keep to it.

## Decisions for leadership

| Decision | Who decides | What the SOC provides |
| --- | --- | --- |
| Shut down business services | {{CISO}} | What is affected, and what shutting down would stop |
| Contact law enforcement | {{LEGAL_CONTACT}} | Timeline and indicators |
| Talk to the attacker or pay | {{CISO}} and {{LEGAL_CONTACT}} | State of the backups and evidence of data theft |
| Notify regulators and customers | {{LEGAL_CONTACT}} | [Time of awareness and affected data](../../program/notification-obligations.md) |

Paying does not guarantee recovery, and it can break sanctions law. The SOC never contacts the attacker.

## Investigate

- How did the attacker get in, and is that way closed?
- Which administrator accounts do they hold?
- Was data stolen before encryption? Assume so until you have evidence that it was not, and run [PB-005](data-exposure.md) alongside.
- How long were they inside? This tells you which backups are clean.

## Remove and recover

1. Close the way in and remove the attacker's access **before** you restore anything.
2. Reset all privileged credentials, and the Kerberos `krbtgt` account twice if a domain controller was reached.
3. Rebuild identity systems first, then critical systems in the order that the business sets.
4. Scan backups in an isolated network before you restore from them.
5. Watch restored systems closely for 30 days.

## Close

1. Confirm that containment held, and that the activity has not come back for 24 hours.
2. Record the result, the root cause, and how the incident was found.
3. For a SEV1 or SEV2, schedule the [post-incident review](../../templates/post-incident-review.md).
4. Open a pull request for anything this playbook got wrong, and for any detection that should have fired.
