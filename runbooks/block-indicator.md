---
id: RB-003
title: Block an indicator
type: runbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
reversible: true
---

# Block an indicator

> Blocks a domain, address, URL, sender, or file hash.

**Needs:** policy editor role in the blocking tool · **Approval:** analyst

## Before you start

- [ ] Search 30 days of logs for the indicator. If ordinary business traffic uses it, talk to {{IT_CONTACT}} first.
- [ ] Check that it is not shared infrastructure, such as a cloud provider, a CDN, or a link shortener. Block the exact URL instead.
- [ ] Choose an end date. Use 90 days for addresses, which change hands often.

## Steps in your tool

| Indicator | Where |
| --- | --- |
| File hash | _{{EDR}}_ |
| Domain or URL | _DNS filter or web proxy_ |
| Address | _Firewall_ |
| Sender or mail domain | _{{EMAIL_PLATFORM}}_ |

Put the case number and the end date in the comment of every block.

## Check that it worked

- A test from an isolated machine is blocked
- The block shows up in {{SIEM}}

## Undo

1. Search the comments for the case number, and remove the entry.
2. Record in the case why you removed it.
