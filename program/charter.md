---
id: PRG-001
title: SOC charter
type: program
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 365
classification: internal
---

# SOC charter

## Mission

The {{ORG_NAME}} SOC detects, investigates, and contains security threats before they cause serious harm to the business.

## Authority

The SOC acts on behalf of {{CISO}}. During a SEV1 or SEV2 incident, the incident commander may do the following without further approval:

- Isolate any endpoint or server that is **not** on the critical systems list
- Disable any user account, including an executive's
- Block any external domain, address, or sender
- Call in {{IR_RETAINER}}

These need the approval of {{CISO}} or their deputy:

- Taking a system on the critical systems list offline
- Shutting down a business service
- Stopping, grounding, or disconnecting a product in the field. This also needs {{PRODUCT_OPS_CONTACT}}, who decides alone when someone could be hurt.
- Contacting law enforcement, a regulator, or the attacker

> Get this section signed before your first incident. A missing mandate is what slows containment down.

## Scope

| In scope | Out of scope |
| --- | --- |
| Corporate endpoints, servers, identity, email, cloud accounts | _Example: customer-managed environments_ |
| _Add your own_ | _Add your own_ |

## Services

| Service | From day one? | Notes |
| --- | --- | --- |
| Alert triage and investigation | Yes | |
| Incident response | Yes | |
| Detection engineering | Yes | Start small. See [detections](../detections/README.md). |
| Threat hunting | Later | Needs reliable log coverage first. |
| Threat intelligence | Later | Start with [priority requirements](../intel/requirements.md). |
| Vulnerability management | Decide | Often belongs to another team. Write down which. |

## Hours

{{SOC_HOURS}}

## Critical systems

Keep the list in the asset inventory and link to it here. Do not copy it into this repository.

Include the stations and backends that control products in the field, factory equipment, and test equipment. Isolating one of these at the wrong moment can hurt someone.

## Approval

| Role | Name | Date |
| --- | --- | --- |
| Executive sponsor | {{CISO}} | |
| SOC lead | {{SOC_LEAD}} | |
