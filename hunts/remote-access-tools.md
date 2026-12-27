---
id: HNT-001
title: Remote access tools that IT does not use
type: hunt
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 365
classification: internal
attack: [T1219]
outcome: not-started
---

# Remote access tools that IT does not use

## Idea

If an attacker used a legitimate remote access tool to keep a way in, we would see that tool running on machines where {{IT_CONTACT}} did not install it.

## Scope

- **Data:** LS-002, and LS-007 if you have it
- **Period:** last 30 days
- **Time limit:** 2 days

## Queries

1. Get the list of approved remote access tools from {{IT_CONTACT}}.
2. List every remote access product seen in process activity, with the number of hosts for each.
3. Remove the approved ones, and look at the rarest first.
4. For each one left, check the parent process, the install path, and the first time it was seen.

## What we found

_Fill in_

## What we could not see

_Fill in, such as machines without {{EDR}}_

## What changes now

- [ ] Add your approved tools to `detections/rules/endpoint/remote-access-tool-started.yml` as an exclusion
- [ ] Block the ones that nobody needs
