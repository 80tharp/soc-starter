---
id: POL-003
title: SOC data handling policy
type: policy
status: template
owner: "{{CISO}}"
last_reviewed: null
review_cycle_days: 365
classification: internal
---

# SOC data handling policy

## Purpose

Protect the sensitive data that the SOC collects while it does its work.

## Requirements

1. Case notes and evidence are stored only in {{CASE_SYSTEM}} and {{EVIDENCE_STORE}}. They are never stored in Git, chat, or personal storage.
2. Secrets are stored only in {{SECRETS_MANAGER}}.
3. Access to cases is limited to people who need it. Insider cases are limited to named people.
4. Evidence is hashed when it is collected, and every handover is recorded with [the custody form](../templates/evidence-log.md).
5. Shared intelligence follows its [Traffic Light Protocol](https://www.first.org/tlp/) marking.
6. Malware samples are kept in password-protected archives in {{EVIDENCE_STORE}} and opened only in an isolated environment.
7. Files, logs, and indicators from a case are not uploaded to public analysis services unless the incident commander approves it. Uploads can expose data and warn the attacker.
8. Evidence is deleted on the retention schedule unless {{LEGAL_CONTACT}} places a hold on it. Some contracts require a hold after an incident, such as the 90 days in [DFARS 252.204-7012](../program/notification-obligations.md#government-contracts-defense-work-and-aviation).
9. Regulated data, such as controlled unclassified information (CUI) and export-controlled technical data, is stored and processed only in systems approved for it. Logs, alerts, and case notes count as regulated data when they contain it, for example in file names or code. {{EXPORT_CONTACT}} confirms who may see export-controlled data, including suppliers and support staff.

What may go into this repository is listed in [data classification](../docs/data-classification.md).

## Exceptions

See [Exceptions](README.md#exceptions).
