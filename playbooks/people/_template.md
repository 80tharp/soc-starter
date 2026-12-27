---
id: PB-000
title: Playbook title
type: people-playbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
attack: []
runbooks: []
---

# Playbook title

> One sentence that says when to use this playbook, and one that says when to use a different one.

## Decide first

| Question | If yes |
| --- | --- |
| _What makes this urgent?_ | _What to do straight away_ |

## Triage

1. _What to check, and where_

**It is a false positive if** _..._

## Contain

1. _Action, with a link to the runbook_

## Investigate

- _Question that has to be answered_

## Remove and recover

1. _Step_

## Tell

| Who | When |
| --- | --- |
| _Role_ | _Trigger_ |

## Close

1. Confirm that containment held, and that the activity has not come back for 24 hours.
2. Record the result, the root cause, and how the incident was found.
3. For a SEV1 or SEV2, schedule the [post-incident review](../../templates/post-incident-review.md).
4. Open a pull request for anything this playbook got wrong, and for any detection that should have fired.
