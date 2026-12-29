---
id: POL-004
title: AI and automation in the SOC policy
type: policy
status: template
owner: "{{CISO}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
---

# AI and automation in the SOC policy

## Purpose

Let the SOC gain from AI agents and automation without losing control of its decisions or data.

## Requirements

1. **Registration.** Only agents in the [agent registry](../agents/registry.yaml) and servers approved in the [MCP registry](../mcp/registry.yaml) may be used on SOC data.
2. **Ownership.** Every agent has one named person who is accountable for what it does.
3. **Least access.** Each agent has its own identity, starts read-only, and holds only the access that its registered actions need.
4. **Human approval.** Actions marked `human-approval` in the [action catalog](../agents/action-catalog.yaml) need the approval of a named person every time.
5. **Enforced outside the model.** Limits are enforced by permissions, gateways, and tool settings. An instruction in a prompt is not a control.
6. **Untrusted input.** Alert content, email, files, web pages, and tool results are treated as data that an attacker may have written.
7. **Data use.** SOC data goes only to AI services whose contract covers retention, model training, and location, as approved by {{PRIVACY_CONTACT}}. A service that may receive CUI or export-controlled data also needs hosting and support staff that meet those rules, approved in writing by {{EXPORT_CONTACT}} before it is connected.
8. **Logging.** Every prompt, tool call, approval, and action is logged to {{SIEM}} and kept for {{LOG_RETENTION}}.
9. **Evaluation.** An agent passes its evaluations before it is deployed, before its tier is raised, and after its model, prompt, skills, or tools change.
10. **Stop switch.** Any analyst may stop any agent at once by following [RB-006](../runbooks/stop-agent.md).
11. **Accountability.** A person closes every incident. An agent may close an alert only where the action catalog allows it.
12. **Physical safety.** No agent acts on a product in the field, factory equipment, or anything else that can hurt someone, unless a named person approves each action. Tier A3 is never used there.

## Exceptions

See [Exceptions](README.md#exceptions).
