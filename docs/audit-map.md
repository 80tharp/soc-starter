# From audit to repository

A discovery audit finds out what is true at your company: what exists, who owns it, and what is missing. This repository is where the SOC acts on the answers. Use this page during the audit, so that you write each answer down once and in the right place.

It works with any audit that covers the areas below. If you do not have one, use the first column as your list of topics.

## What goes where

| Audit area | What you learn | Put it in |
| --- | --- | --- |
| Regulatory scope | Which contracts and laws apply, and their deadlines | [Notification obligations](../program/notification-obligations.md) |
| Governance and mandate | Who the SOC reports to, and what it may do without asking | [Charter](../program/charter.md), [roles](../program/roles.md) |
| Assets and architecture | Zones, owners, critical systems | Asset inventory. Link to it from the [charter](../program/charter.md#critical-systems). |
| Physical security networks | Badge and camera systems, and who runs them | LS-027 in [log sources](../detections/log-sources.yaml) |
| Identity and access | Identity provider, administrators, how leavers lose access | `IDENTITY_PROVIDER` in `org-values.yaml`, LS-003, LS-017, [RB-002](../runbooks/disable-account.md) |
| Data and regulated enclaves | Where sensitive data lives, and who may see it | [Data handling policy](../policies/data-handling.md), LS-020, LS-021 |
| Logging coverage | Which logs exist, for how long, and which are missing | [Log sources](../detections/log-sources.yaml) |
| Existing tools | What is already paid for | `org-values.yaml`, then pick or delete a [stack](../stacks/README.md) |
| Threat model | Who would attack you, and how | [Intelligence requirements](../intel/requirements.md), then the [detection catalog](../detections/catalog.yaml) |
| Insider threat | What monitoring is allowed, and who handles a case | [PB-007](../playbooks/people/insider-data-theft.md), LS-028, LS-029 |
| Incident response | Plan, outside help, who files reports | [Incident response policy](../policies/incident-response.md), [playbooks](../playbooks/README.md), `IR_RETAINER` |
| Vulnerabilities and suppliers | Who fixes what, and how fast | Services table in the [charter](../program/charter.md#services), LS-019 |
| Build pipeline and code signing | How software is built, signed, and released | LS-010, LS-023 |
| Products in the field | Who may stop a product, and what it can log | [PB-008](../playbooks/people/attack-on-a-fielded-product.md), LS-024, LS-025 |
| Readiness for AI | Which data an AI service may see, and what agents may do | [AI policy](../policies/ai-and-automation.md), [agent registry](../agents/registry.yaml), [MCP registry](../mcp/registry.yaml) |
| People and operating model | Hours, headcount, outside provider | `SOC_HOURS`, [roles](../program/roles.md) |
| Metrics baseline | Today's numbers, even when they are zero | [Metrics](../program/metrics.md#baseline) |

## What must stay out

The audit describes your weak points, so most of its raw results do not belong in Git, even in your private copy. Keep the findings register, network diagrams, asset lists, and open vulnerabilities in the systems that [data classification](data-classification.md) names, and link to them.

## Logging coverage

| In a coverage matrix | In `log-sources.yaml` |
| --- | --- |
| Not generated, or the product cannot send it | `not-available` |
| Generated, but not in the SIEM | `planned` |
| Being connected | `onboarding` |
| In the SIEM, parsed, and tested | `active` |
| Used to arrive, and stopped | `broken` |

The priorities in the file are a starting point. For example, raise LS-010 (Git platform) to 1 if your source code is what an attacker wants most.

Also check for logs that audits often forget: the SIEM's own audit log (LS-014), the EDR console (LS-013), and what your AI agents do (LS-009).

## Autonomy levels

Many audits use levels from 0 to 4 for AI. They match the [tiers](../agents/README.md#autonomy-tiers) here closely:

| Audit level | Tier | Difference |
| --- | --- | --- |
| 0 Assist | A0 Observe | None that matters |
| 1 Recommend | A1 Recommend | None that matters |
| 2 Act with approval | A2 Act with approval | None that matters |
| 3 Act, then notify | A3 Act within limits | Here the limits are written down, and only actions marked `autonomous_ok` count |
| 4 Autonomous | None | Not supported on purpose |

## Order of work

The audit and the [first 90 days](../program/roadmap.md) run side by side. Do not wait for the audit to finish before you can respond to an incident.

| Days | From the audit | In this repository |
| --- | --- | --- |
| 1 to 30 | Interviews, contracts and deadlines, logging coverage, tools | Charter, contacts, log sources, and the first three playbooks |
| 31 to 60 | Close the worst gaps that you found | Connect the priority 1 logs, deploy the first detections |
| 61 to 90 | Measure again against the baseline | Metrics, and one read-only agent in shadow mode |
