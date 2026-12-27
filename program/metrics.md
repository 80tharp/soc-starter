---
id: PRG-007
title: Metrics
type: program
status: template
owner: "{{SOC_LEAD}}"
last_reviewed: null
review_cycle_days: 180
classification: internal
---

# Metrics

Measure to improve the work, not to rank people. Report the median and the 90th percentile, because averages hide the bad days.

| Metric | Definition | Why it matters | Watch out for |
| --- | --- | --- | --- |
| Time to acknowledge | Alert created until someone starts on it | Staffing and noise | Clicking "acknowledge" without looking |
| Time to contain | Incident confirmed until the spread is stopped | The outcome that limits damage | Leave out false positives |
| False positive rate per rule | False positives divided by all closed alerts for that rule | What to tune next | Rules that fire fewer than 10 times |
| Log source health | Sources reporting on time, divided by sources expected | You cannot detect what you cannot see | Sources that nobody listed |
| Detection test coverage | Deployed rules with a passing test, divided by deployed rules | Whether detections still work | |
| Missed detections | Incidents found some other way first | The most honest measure you have | Under-reporting |
| Review follow-through | Post-incident actions closed on time | Whether you learn | Easy actions chosen on purpose |
| Agent agreement | Agent results that match the analyst's, by result type | Whether to raise or lower an agent's tier | Analysts who simply accept the agent's answer |

Do not set targets for the number of alerts closed. People will meet them.

## Baseline

| Metric | First value | Date | Target |
| --- | --- | --- | --- |
| | | | |
