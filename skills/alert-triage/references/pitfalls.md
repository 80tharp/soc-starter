# Triage pitfalls

- **"The file is signed."** Attackers steal certificates and use signed system tools.
- **"The lookup came back clean."** New infrastructure has no reputation yet. Clean often means unknown.
- **"The tool blocked it."** Ask what happened before the block, and whether another attempt worked.
- **"That person is an administrator, so it is normal."** Administrator accounts are the ones worth stealing.
- **"There are no logs, so nothing happened."** Missing logs are a finding. See `runbooks/silent-log-source.md`.
- **"It fired 50 times last week, and it was always harmless."** Check that this one matches those in host, account, parent process, and destination.
- **"The user said that it was them."** Confirm by phone. The attacker may be reading the chat.
