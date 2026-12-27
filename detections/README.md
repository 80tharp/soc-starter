# Detections

Detection rules are code here: written in [Sigma](https://sigmahq.io), reviewed in pull requests, and tested on every change.

| Path | Purpose |
| --- | --- |
| [rules/](rules/) | One Sigma rule per file, grouped by `endpoint`, `identity`, and `cloud` |
| [tests/](tests/) | Sample events for each rule: some must match, some must not |
| [catalog.yaml](catalog.yaml) | Links each rule to its owner, log source, playbook, and state |
| [log-sources.yaml](log-sources.yaml) | Which logs exist, who owns them, and which are missing |

## Life of a rule

| State in the catalog | Meaning |
| --- | --- |
| `proposed` | Merged and tested here, but not deployed |
| `silent` | Deployed, and it records matches without alerting anyone. Two weeks is typical. |
| `alerting` | Creates alerts that people act on |
| `retired` | Switched off. The reason is in the pull request. |

A rule reaches `alerting` only when it has a passing test, a playbook, an owner, and an acceptable number of false positives.

## Add or change a rule

1. Copy [rules/_template.yml](rules/_template.yml), and generate a new `id`.
2. Add a test file with the same name in `tests/`.
3. Add the rule to the catalog.
4. Run `python scripts/test_detections.py`.

## Deploy to your SIEM

Sigma rules are converted to your SIEM's query language. Find your backend and install it:

```bash
sigma plugin list
sigma plugin install <backend>
sigma convert -t <backend> -p <pipeline> detections/rules/
```

Field names differ between SIEMs, so test every converted rule on real data. Add automatic deployment once you trust the conversion. The job should use its own account that can only manage detection rules.

## Take in rules from others

[SigmaHQ](https://github.com/SigmaHQ/sigma) has thousands of rules. Import the few that match your [intelligence requirements](../intel/requirements.md), rather than all of them. Keep the original `id` and `author`, and check the license: SigmaHQ uses the Detection Rule License, which requires attribution.
