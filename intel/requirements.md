---
id: INT-001
title: Priority intelligence requirements
type: intel
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 90
classification: internal
---

# Priority intelligence requirements

Keep this to five questions at most. Each one names the person who uses the answer and the decision that depends on it.

| # | Question | Who needs it | Decision it supports | Sources |
| --- | --- | --- | --- | --- |
| 1 | Which attackers target companies like {{ORG_NAME}}, and how do they get in? | {{CISO}} | Where to invest | Industry sharing group, vendor reports |
| 2 | Which vulnerabilities that are being exploited now affect systems we expose to the internet? | {{IT_CONTACT}} | What to patch this week | CISA KEV, vendor advisories |
| 3 | Are our credentials or data for sale or already leaked? | SOC | Which accounts to reset | Leak monitoring |
| 4 | Which techniques did we fail to detect in the last quarter? | Detection engineers | What to build next | Incidents, exercises |
| 5 | _Your own question_ | | | |

## From a report to a detection

1. Does it match a question above? If not, file it and move on.
2. Pull out the behavior, not only the addresses and hashes.
3. Check whether a rule already covers it in `detections/catalog.yaml`.
4. Open a detection request or a hunt.
