---
id: PRG-002
title: First 90 days
type: program
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 90
classification: internal
---

# First 90 days

The order matters more than the dates. Each phase makes the next one useful.

## Days 1 to 30: be able to respond

- [ ] Agree the [charter](charter.md), including containment authority
- [ ] Agree [severity levels](severity.md) and [roles](roles.md)
- [ ] List [notification obligations](notification-obligations.md) with {{LEGAL_CONTACT}}
- [ ] Set up {{OUT_OF_BAND_CHANNEL}} and test it
- [ ] Set up {{CASE_SYSTEM}} and restrict who can read it
- [ ] Confirm the contract and phone number for {{IR_RETAINER}}
- [ ] Inventory [log sources](../detections/log-sources.yaml), including the ones that are missing
- [ ] Adapt [PB-001 phishing](../playbooks/people/phishing.md), [PB-002 account compromise](../playbooks/people/account-compromise.md), and [PB-004 ransomware](../playbooks/people/ransomware.md)
- [ ] Try out [host isolation](../runbooks/isolate-endpoint.md) and [account disablement](../runbooks/disable-account.md) on a test machine and a test account

**You are done when** someone who is woken at 3 AM can contain a compromised laptop or account without asking for permission.

## Days 31 to 60: see the important things

- [ ] Connect identity, endpoint, email, and cloud audit logs to {{SIEM}}
- [ ] Follow the setup order in [stacks/](../stacks/README.md) if your products are listed there
- [ ] Set up alerts for log sources that go quiet
- [ ] Deploy the starter detections and tune them against your own data
- [ ] Give every alert a playbook, and turn off the ones that nobody acts on
- [ ] Approve the [incident response](../policies/incident-response.md) and [data handling](../policies/data-handling.md) policies
- [ ] Run the first [tabletop exercise](../training/tabletop-ransomware.md)

**You are done when** every alert that fires has an owner, a playbook, and a reason to exist.

## Days 61 to 90: improve and assist

- [ ] Start weekly [metrics](metrics.md)
- [ ] Approve the [AI and automation policy](../policies/ai-and-automation.md)
- [ ] Connect one read-only MCP server and run one agent in shadow mode at tier A1
- [ ] Measure that agent against analyst decisions with the [evaluations](../agents/evals/README.md)
- [ ] Run the first [hunt](../hunts/README.md)
- [ ] Present results and next-year needs to {{CISO}}

**You are done when** you can show, with numbers, what the SOC caught, what it missed, and what it needs next.
