---
name: detection-authoring
description: Writes, tests, and documents a Sigma detection rule in this repository. Use when creating a new detection, tuning a noisy rule, or turning a hunt, incident, or threat report into an alert.
license: MIT-0
compatibility: Requires Python 3.11+ and the packages in requirements.txt
metadata:
  owner: soc-lead
  version: "0.1.0"
---

# Detection authoring

## Steps

1. **Describe the behavior** in one sentence. Prefer behavior that is hard for the attacker to change over a single hash or address.
2. **Check the data.** Find the source in `detections/log-sources.yaml`. If its status is not `active`, stop and report the gap.
3. **Check for an existing rule** in `detections/catalog.yaml`. Improve it instead of adding a near-copy.
4. **Write the rule** from `detections/rules/_template.yml`. See [references/sigma-notes.md](references/sigma-notes.md).
5. **Write the tests** in `detections/tests/<rule-name>.yaml`. Include at least one event that matches, and one similar event that must not.
6. **Add it to the catalog** with an owner, a log source, and a playbook. If no playbook fits, say so in the pull request.
7. **Run** `python scripts/test_detections.py` and `python scripts/validate.py`.
8. **Open a pull request.** Include how often it would have fired in the last 30 days, if you can query that.

## Tuning

- Exclude as narrowly as you can: account **and** host **and** command, not the account alone.
- Add a comment to every exclusion with the reason and the date.
- Add the false positive to the tests as a `no_match` event, so that it stays fixed.
- Ask how an attacker could hide behind the exclusion.
