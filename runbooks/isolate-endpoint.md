---
id: RB-001
title: Isolate an endpoint
type: runbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
reversible: true
---

# Isolate an endpoint

> Cuts a machine off from the network while {{EDR}} keeps its connection, so that you can still investigate.

**Needs:** responder role in {{EDR}} · **Approval:** analyst for workstations, incident commander for servers, {{CISO}} for critical systems

## Before you start

- [ ] Confirm the host name **and** the device ID. Host names get reused.
- [ ] Check the critical systems list
- [ ] Tell the user by phone if you can. Their chat and email will stop working.

## Steps in your tool

1. _Open the device in {{EDR}}_
2. _Start isolation, and put the case number in the comment_

If {{EDR}} is not on the machine, block its switch port or wireless access through {{IT_CONTACT}}.

## Check that it worked

- {{EDR}} shows the device as isolated
- {{EDR}} can still collect data from it
- No new network connections appear in {{SIEM}}

## Undo

1. Get the approval of the person who leads the case.
2. Confirm that the machine was rebuilt or cleared.
3. _Release the device in {{EDR}}_
4. Record the time in the case.
