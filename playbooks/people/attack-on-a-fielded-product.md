---
id: PB-008
title: "Attack on a fielded product"
type: people-playbook
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
attack: [T1078, T1195.002, T1553.002]
runbooks: [RB-002, RB-003, RB-004]
---

# Attack on a fielded product

> Use this when someone may be interfering with a product that is out in the world, such as an aircraft, a drone, a sensor, or a vehicle, or with the ground stations and backend that control it. Delete this playbook if you do not operate or support such products.

**Safety comes before evidence.** {{PRODUCT_OPS_CONTACT}} decides what happens to a product that is operating. The SOC advises, and never sends a command to a product itself.

## Decide first

| Question | If yes |
| --- | --- |
| Could someone be hurt right now? | Call {{PRODUCT_OPS_CONTACT}} at once and follow the operational emergency procedure. Do not wait for proof. |
| Is a product, a ground station, or the fleet backend under someone else's control? | SEV1 |
| Can the same weakness reach more than one product? | Ask {{PRODUCT_OPS_CONTACT}} whether to stop the whole fleet |
| Has a unit been lost, stolen, or captured? | Treat its keys, credentials, and stored data as exposed |
| Has a signing key or the build system been touched? | Stop all updates to products until you know which releases to trust |

## Triage

1. Write down the time you became aware, in UTC, and the product's own clock time. They often differ.
2. With {{PRODUCT_OPS_CONTACT}} and {{ENGINEERING_CONTACT}}, separate the possible causes: a fault, operator error, interference such as jamming or false positioning signals, and unauthorized access.
3. Check sign-ins, configuration changes, and commands in the fleet backend and on the ground stations.
4. Check whether the installed software matches a signed release.
5. Look for the same signs on other units, and in the build and signing systems.

**It is a false positive if** {{ENGINEERING_CONTACT}} finds a fault that explains everything you saw. Strange behavior in one unit alone is more often a fault than an attack, but record why you decided.

## Contain

1. {{PRODUCT_OPS_CONTACT}} brings affected products to a safe state, by the means they already practice.
2. Disable the operator accounts and keys involved with [RB-002](../../runbooks/disable-account.md). Ask first whether a product that is operating depends on them.
3. Isolate a ground station only when {{PRODUCT_OPS_CONTACT}} confirms that it controls nothing.
4. Block hostile addresses at the fleet backend with [RB-003](../../runbooks/block-indicator.md).
5. Pause software updates to products.

## Investigate

- How did the attacker reach the product: radio link, backend, ground station, update, supplier, or physical access?
- What could they do, and what did they do?
- Which other units, versions, and customers share the weakness?
- Which data and keys were on the unit?

Keep telemetry, ground station disks, and backend logs with [RB-004](../../runbooks/preserve-evidence.md). Do not power up or repair a recovered unit before {{ENGINEERING_CONTACT}} and {{LEGAL_CONTACT}} agree. After an accident, an investigating authority may control the wreckage and the records.

## Remove and recover

1. Fix the weakness, and test the fix on a unit that is not in service.
2. Replace the keys and credentials that were exposed.
3. Release a signed update, and confirm that each unit has it.
4. {{PRODUCT_OPS_CONTACT}} approves the return to service.

## Tell

| Who | When |
| --- | --- |
| {{PRODUCT_OPS_CONTACT}} | At once, for any suspicion |
| {{CISO}} and {{ENGINEERING_CONTACT}} | At once, for SEV1 and SEV2 |
| {{LEGAL_CONTACT}} | At once. Safety and contract deadlines can be immediate. See [notification obligations](../../program/notification-obligations.md). |
| {{EXPORT_CONTACT}} | When a unit or its technical data may have been lost |
| Customers who operate the product | {{LEGAL_CONTACT}} and {{PRODUCT_OPS_CONTACT}} decide |

## Close

1. Confirm that containment held, and that the activity has not come back for 24 hours.
2. Record the result, the root cause, and how the incident was found.
3. For a SEV1 or SEV2, schedule the [post-incident review](../../templates/post-incident-review.md).
4. Open a pull request for anything this playbook got wrong, and for any detection that should have fired.
