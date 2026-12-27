---
id: POL-001
title: Incident response policy
type: policy
status: template
owner: "{{CISO}}"
last_reviewed: null
review_cycle_days: 365
classification: internal
---

# Incident response policy

## Purpose

Make sure that {{ORG_NAME}} handles security incidents quickly, consistently, and lawfully.

## Applies to

All staff, contractors, systems, and data of {{ORG_NAME}}, including services that suppliers run.

## Requirements

1. Everyone reports a suspected incident to {{SOC_EMAIL}} or {{SOC_PHONE}} as soon as they notice it. Nobody is punished for a report made in good faith.
2. The SOC rates every incident with the [severity levels](../program/severity.md).
3. Every SEV1 and SEV2 has a named incident commander.
4. The SOC holds the containment authority that the [charter](../program/charter.md) grants.
5. Evidence is preserved before systems are rebuilt, unless waiting would cause greater harm. The incident commander records that decision.
6. {{LEGAL_CONTACT}} decides whether to notify regulators, customers, or law enforcement.
7. Only {{COMMS_CONTACT}} speaks publicly about an incident.
8. Nobody contacts or pays an attacker without the approval of {{CISO}} and {{LEGAL_CONTACT}}.
9. Every SEV1 and SEV2 gets a blameless [post-incident review](../templates/post-incident-review.md) within 10 business days of closure.
10. The response plan is exercised at least twice a year.

## Exceptions

See [Exceptions](README.md#exceptions).
