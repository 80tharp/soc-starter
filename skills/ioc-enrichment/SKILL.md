---
name: ioc-enrichment
description: Looks up indicators of compromise (IP addresses, domains, URLs, file hashes, email senders) in approved sources and summarizes what is known. Use when an alert, email, or case contains an indicator that needs context or reputation.
license: MIT-0
metadata:
  owner: soc-lead
  version: "0.1.0"
---

# Indicator enrichment

## Rules

- Use only the sources in `intel/sources.yaml`.
- Look up, never visit. Do not open URLs or download files.
- Look up hashes, and never upload files. Uploads can become public and can warn the attacker.
- Do not send internal host names, usernames, or private addresses to an outside service.
- Respect Traffic Light Protocol markings when you copy results.

## Steps

1. **Clean up** the indicator. Undo defanging for the lookup, and write it defanged in notes, such as `198.51.100[.]7`.
2. **Skip** private addresses and your own domains. Look those up in the asset inventory.
3. **Look inside first.** When was it first seen in {{SIEM}}, on how many hosts, and by whom? This matters more than outside reputation.
4. **Look outside** in at least two independent sources.
5. **Check for shared infrastructure.** Cloud providers, CDNs, and VPN exits serve good and bad traffic from one address.
6. **Check the dates.** An address that was bad a year ago may have a new owner.

## Output

| Indicator | Type | First seen here | Hosts | Outside verdict | Sources | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `example[.]com` | domain | 2026-01-05 | 2 | suspicious | two names | registered 3 days earlier |

Use `malicious`, `suspicious`, `clean`, or `unknown`. Never turn a failed lookup into `clean`.
