---
name: elastic-rule-tuning
description: Adds, tunes, or deploys detection rules in Elastic Security. Use when choosing prebuilt rules, reducing false positives, writing an exception, converting a Sigma rule from this repository to ES|QL, or moving a rule from silent to alerting.
license: MIT-0
metadata:
  owner: soc-lead
  version: "0.1.0"
---

# Tune detection rules in Elastic

Draft the change. A person applies it in Kibana, or approves the pull request that does.

## Prebuilt rule or your own?

1. Look for a prebuilt rule first, in `stacks/elastic-crowdstrike/prebuilt-rules.yaml` and then in Kibana. Elastic maintains those.
2. Write your own Sigma rule only for a gap, or for something about your company. Follow the `detection-authoring` skill.
3. Do not copy the text of a prebuilt rule into this repository. Refer to it by name and ID, because it has its own license.

## Turn on a prebuilt rule

1. Check that the integration sends data, with the `log-source-check` skill. A rule without data never fails. It just stays quiet.
2. Preview the rule on the last 7 to 14 days, and count the alerts per day.
3. Read a sample of 10. How many would a person act on?
4. Add the playbook from the list, and an owner.
5. Turn it on without notifications for two weeks. Then decide: alert, tune, or turn off.

## Deploy a rule from this repository

1. Run `python scripts/convert_detections.py --target elastic`. The query is in `build/queries/elastic/`.
2. Run the query on real data in Kibana first. The sample tests do not prove that your fields are filled in.
3. Create an ES|QL rule with that query. Copy the title, description, severity, ATT&CK technique, and Sigma `id` from the rule file.
4. Set the look-back to be longer than the interval plus the usual delay of that source.
5. Change the state in `detections/catalog.yaml` in a pull request.

## Tune

- Prefer an exception to a changed query, so that updates of prebuilt rules keep working.
- Make it narrow: user **and** host **and** command line. Ask how an attacker could hide behind it.
- Give every exception a reason, an owner, and an end date.
- Suppress repeats by host and user before you raise a threshold.
- Never exclude a value that an attacker chooses, such as a file name alone.

## Check for blind spots

- **Rule failures.** Look at the execution results. A rule can fail on a missing field or stop at its alert limit.
- **Null values.** In ES|QL, `NOT field == "x"` also drops events that do not have the field.
- **Duplicates.** Falcon alerts can arrive through two prebuilt rules. Keep one.
- **Late data.** Microsoft 365 events can arrive after the rule has already looked.

## Output

What you would change, the number of alerts per day before and after, the true positives that the change would have hidden, and the text of the exception.
