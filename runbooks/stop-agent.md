---
id: RB-006
title: Stop an AI agent
type: runbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
reversible: true
---

# Stop an AI agent

> Stops an agent that is behaving in a harmful, wrong, or unexplained way. Any analyst may do this without asking first.

**Needs:** access to the agent platform and {{SECRETS_MANAGER}} · **Approval:** none

## Steps in your tool

1. _Turn the agent off in its platform_
2. Revoke its credentials in {{IDENTITY_PROVIDER}} or {{SECRETS_MANAGER}}. This works even when the platform does not respond.
3. Reject any of its approval requests that are still waiting.
4. Set its `status` to `suspended` in `agents/registry.yaml`.
5. Tell the agent's owner and {{SOC_CHANNEL}} that the queue is back with people.

## Find out what it did

1. Pull its log of tool calls, approvals, and actions from {{SIEM}}.
2. Undo wrong actions with the matching runbooks.
3. Look again at every alert it closed since its behavior changed.
4. If something it read may have steered it, treat that as a security incident and keep the input as evidence.

## Check that it worked

- No tool calls appear after the revocation time
- The old credentials are rejected

## Undo

1. The owner explains the cause and fixes it.
2. The agent passes its [evaluations](../agents/evals/README.md), including a new case for this failure.
3. It restarts one tier lower than before.
