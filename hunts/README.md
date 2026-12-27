# Hunts

A hunt looks for threats that no rule has caught. It starts with a testable idea and ends with something that lasts: a new rule, a closed logging gap, or a documented "not found".

1. Create a hunt with `python scripts/new.py hunt "Rare remote access tools"`.
2. Limit it to a set number of days.
3. Record the queries and the conclusions here. Hosts, usernames, and raw results stay in {{CASE_SYSTEM}}.
4. If you find something malicious, stop hunting and open a case.

"Not found" is a useful result only when the data was there. Always write down what you could not see.

## Ideas to start with

| Idea | Needs |
| --- | --- |
| [Remote access tools that IT does not use](remote-access-tools.md) | Endpoint process activity |
| App permissions that let an outside app read mail | Email and identity audit logs |
| Service accounts that sign in interactively | Identity sign-ins |
| Cloud access keys used from a new network | Cloud audit trail |
