---
id: RB-004
title: Preserve evidence
type: runbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
reversible: null
---

# Preserve evidence

> Collects evidence so that it can be trusted later, including by a court.

**Needs:** responder role in {{EDR}}, write access to {{EVIDENCE_STORE}} · **Approval:** none. For a suspected insider, talk to {{LEGAL_CONTACT}} first.

## Before you start

- [ ] Isolate the machine, but leave it switched on
- [ ] Start an [evidence log](../templates/evidence-log.md)
- [ ] Do not sign in with a privileged account. It leaves credentials behind for the attacker.

## Collect, starting with what disappears first

1. Memory
2. Running processes, network connections, and signed-in users
3. Event logs, and logs that rotate quickly
4. Disk image, or the relevant files
5. Cloud and SaaS logs. Check their retention today, because some are gone within days.

## Steps in your tool

1. _Collect with {{EDR}}_
2. Record a SHA-256 hash of every item as you collect it.
3. Upload it to {{EVIDENCE_STORE}} under the case number.
4. Work on a copy, never on the original.

## Check that it worked

- The hash in {{EVIDENCE_STORE}} matches the hash in the log
- The log shows who collected each item, when, and from where
- {{LEGAL_CONTACT}} has said how long to keep it. [Some contracts set a minimum](../program/notification-obligations.md#government-contracts-defense-work-and-aviation), such as 90 days.
