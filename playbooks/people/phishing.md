---
id: PB-001
title: Phishing
type: people-playbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
attack: [T1566, T1566.001, T1566.002, T1204.002]
runbooks: [RB-001, RB-002, RB-003, RB-004]
---

# Phishing

> Use this when someone reports a suspicious message or a mail alert fires. If someone already entered their password, also open [PB-002](account-compromise.md). If a file was run, also open [PB-003](endpoint-malware.md).

## Decide first

| Question | If yes |
| --- | --- |
| Did anyone enter a password or approve an MFA prompt? | Go to [PB-002](account-compromise.md) now, then come back |
| Did anyone open an attachment or run a file? | Go to [PB-003](endpoint-malware.md) now, then come back |
| Does it ask for a payment or a change of bank details? | Call finance by phone and stop the payment. Treat as SEV2. |
| Did more than 10 people receive it? | Remove the message before you finish the analysis |

## Triage

1. Get the original message with full headers. A forwarded copy loses them.
2. Check the real sender, the reply-to address, and the SPF, DKIM, and DMARC results.
3. Look up links and attachment hashes in your intelligence tools. Do not open links on your own workstation.
4. Search {{EMAIL_PLATFORM}} for every recipient of the same sender, subject, link, or attachment.
5. Check proxy and DNS logs for anyone who visited the link.

**It is a false positive if** the sender is verified, the message was expected, and the links go where they claim to. Passing SPF and DKIM alone does not prove that a message is safe.

## Contain

1. Remove the message from all mailboxes.
2. Block the sender, domain, and link with [RB-003](../../runbooks/block-indicator.md).
3. For anyone who clicked, reset sessions and password with [RB-002](../../runbooks/disable-account.md).
4. For anyone who ran a file, isolate the machine with [RB-001](../../runbooks/isolate-endpoint.md).

## Investigate

- Who received, opened, clicked, and entered details? Keep four separate lists.
- Was it targeted? What do the recipients have in common?
- Did it come from a compromised partner or an internal account?
- Were mailbox rules or app permissions created afterwards?

## Remove and recover

1. Delete any mailbox rules and app permissions that the attacker created.
2. Restore access for affected people, and tell them what happened.
3. Thank the person who reported it. That keeps reports coming.

## Tell

| Who | When |
| --- | --- |
| Recipients | When the message reached more than 10 people |
| {{IT_CONTACT}} | When mail flow or blocks may affect the business |
| {{LEGAL_CONTACT}} | When personal data or money was lost |
| The impersonated partner | When their account was used. Phone a number you already had. |

## Close

1. Confirm that containment held, and that the activity has not come back for 24 hours.
2. Record the result, the root cause, and how the incident was found.
3. For a SEV1 or SEV2, schedule the [post-incident review](../../templates/post-incident-review.md).
4. Open a pull request for anything this playbook got wrong, and for any detection that should have fired.
