---
id: POL-002
title: Logging and monitoring policy
type: policy
status: template
owner: "{{CISO}}"
last_reviewed: null
review_cycle_days: 365
classification: internal
---

# Logging and monitoring policy

## Purpose

Make sure that the SOC has the records it needs to detect and investigate threats.

## Requirements

1. These sources send logs to {{SIEM}}: identity provider, endpoints, servers, email, cloud audit trails, remote access, internet-facing systems, administrative tools, and AI agent and MCP activity.
2. Every source is listed in the [log source inventory](../detections/log-sources.yaml) with an owner.
3. Logs are kept for {{LOG_RETENTION}}.
4. Clocks are synchronized, and timestamps are stored in UTC.
5. Administrators of a system cannot change or delete its logs in {{SIEM}}.
6. The SOC is alerted when a required source stops reporting.
7. Logs do not contain passwords, tokens, or full payment card numbers.
8. A new system goes live only after its logging has been agreed with the SOC.
9. Monitoring of staff follows the law and the privacy notice. {{PRIVACY_CONTACT}} approves new kinds of monitoring.

## Exceptions

See [Exceptions](README.md#exceptions).
