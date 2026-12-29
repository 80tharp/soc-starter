---
id: PRG-005
title: Notification obligations
type: program
status: template
owner: "{{LEGAL_CONTACT}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
---

# Notification obligations

**{{LEGAL_CONTACT}} owns this page.** The rows below are common examples to start the conversation, not legal advice. Confirm which ones apply, the exact trigger, and the current rule.

| Obligation | Example deadline | Clock starts | Applies to us? | Who files |
| --- | --- | --- | --- | --- |
| GDPR, Article 33 | 72 hours, to the supervisory authority | When you become aware of a personal data breach | _Confirm_ | |
| SEC Form 8-K, Item 1.05 | 4 business days | When you determine that the incident is material | _Confirm_ | |
| NIS2 | Early warning in 24 hours, notification in 72 hours, final report in 1 month | When you become aware of a significant incident | _Confirm_ | |
| HIPAA breach rule | Without unreasonable delay, 60 days at most | On discovery | _Confirm_ | |
| US state breach laws | Varies by state | Varies | _Confirm_ | |
| Cyber insurance | Read the policy | Often before you hire outside help | _Confirm_ | |
| Customer contracts | Often 24 to 72 hours | Read each contract | _Confirm_ | |

### Government contracts, defense work, and aviation

Delete this table if none of it applies. The rules were checked against the linked sources on 2026-12-29.

| Obligation | Example deadline | Clock starts | Applies to us? | Who files |
| --- | --- | --- | --- | --- |
| [DFARS 252.204-7012](https://www.ecfr.gov/current/title-48/chapter-2/subchapter-H/part-252/subpart-252.2/section-252.204-7012), cyber incident report to the US Department of Defense | 72 hours | When you discover the incident | _Confirm_ | |
| DFARS 252.204-7012, keep images of affected systems and relevant monitoring data | At least 90 days | When you submit the report | _Confirm_ | |
| DFARS 252.204-7012, send isolated malware to the DoD Cyber Crime Center | No fixed deadline in the clause | When you isolate malware connected to a reported incident | _Confirm_ | |
| DFARS 252.204-7012, give the prime contractor the DoD report number | As soon as practicable | When you have reported to DoD as a subcontractor | _Confirm_ | |
| Prime contractor, under the subcontract | Read each contract. It can be shorter than 72 hours. | Read each contract | _Confirm_ | |
| [32 CFR 117.8](https://www.law.cornell.edu/cfr/text/32/117.8), cleared contractors: incident on a classified system | Immediately | When you discover the incident | _Confirm_ | {{FACILITY_SECURITY_CONTACT}} |
| 32 CFR 117.8, cleared contractors: possible espionage, to the FBI | Promptly, in writing | When you learn of it | _Confirm_ | {{FACILITY_SECURITY_CONTACT}} |
| Export-controlled data reached someone who may not have it | Ask counsel | Ask counsel | _Confirm_ | {{EXPORT_CONTACT}} |
| [49 CFR 830.5](https://www.law.cornell.edu/cfr/text/49/830.5), aircraft accident or listed serious incident, to the NTSB | Immediately | When it happens. Ask counsel which unmanned aircraft are covered. | _Confirm_ | {{PRODUCT_OPS_CONTACT}} |
| [14 CFR 107.9](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-A/section-107.9), small drone accident with serious injury, loss of consciousness, or property damage above $500, to the FAA | 10 calendar days | When the operation took place | _Confirm_ | {{PRODUCT_OPS_CONTACT}} |
| [CIRCIA](https://natlawreview.com/article/circia-final-rule-nears-completion-prepare-now-new-cyber-incident-reporting), critical infrastructure, to CISA | 72 hours for an incident, 24 hours for a ransom payment. **Not in force yet** in December 2026. | When you reasonably believe that it occurred, or when you pay | _Watch_ | |

> Reporting to the Department of Defense under DFARS 252.204-7012 needs a DoD-approved medium assurance certificate. Get it before your first incident, because you cannot file without it.

## What the SOC does

1. Record the time that you became aware, in UTC, in the case. Several clocks depend on it.
2. Call {{LEGAL_CONTACT}} for every SEV1 and SEV2, and for any case that involves personal data, or data that a contract or export law controls. Do this early, even when facts are missing.
3. Write facts in the case, not guesses about law or blame.
4. Leave the decision to notify to legal.
