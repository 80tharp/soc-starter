---
id: TRN-001
title: Analyst onboarding
type: training
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
---

# Analyst onboarding

## Before day one

- [ ] Accounts: {{SIEM}}, {{EDR}}, {{CASE_SYSTEM}}, {{IDENTITY_PROVIDER}} (read-only), this repository
- [ ] Phishing-resistant MFA
- [ ] Added to {{SOC_CHANNEL}} and {{OUT_OF_BAND_CHANNEL}}
- [ ] A buddy is assigned

## Week 1: learn

- [ ] Read the [charter](../program/charter.md), [severity levels](../program/severity.md), and [data handling policy](../policies/data-handling.md)
- [ ] Read all people playbooks
- [ ] Read [AGENTS.md](../AGENTS.md), and learn [how to stop an agent](../runbooks/stop-agent.md)
- [ ] Watch a full shift

## Week 2: work together

- [ ] Triage 10 alerts with your buddy
- [ ] Isolate a test machine and disable a test account, using the runbooks
- [ ] Fix one thing in this repository with a pull request

## Weeks 3 and 4: work alone, with review

- [ ] Triage alerts, with your buddy checking every closure
- [ ] Review 10 agent recommendations, and explain where you disagree
- [ ] Write one shift handover

## Ready for on-call when

- [ ] You contained a simulated account compromise without help
- [ ] You can say who approves taking a critical system offline
- [ ] {{SOC_LEAD}} and your buddy agree
