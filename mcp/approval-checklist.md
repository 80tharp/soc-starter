# MCP server approval checklist

Copy this into the pull request that adds or changes a server.

## Source

- [ ] We know who maintains it, and it comes from the vendor or a source we reviewed
- [ ] The version is pinned to an exact version or digest, and we checked for look-alike package names
- [ ] We read the code or the vendor's security documentation

## Access

- [ ] It has its own credential, with the narrowest scope that works
- [ ] We tested that the credential **cannot** do what it should not do, such as writing with a read-only token
- [ ] The credential is short-lived, or has a rotation date
- [ ] The server accepts only tokens that were issued for it, and does not pass a user's token on to other systems

## Tools

- [ ] `allowed_tools` lists exact names, and we left out the ones we do not need
- [ ] We read every tool description, and none contains hidden or unrelated instructions
- [ ] We saved a hash of the tool definitions, so that we notice changes
- [ ] Tools that change something need approval outside the model

## Data

- [ ] We know the most sensitive data it can return, and the agent and model provider are approved for it
- [ ] If it can return CUI or export-controlled data, {{EXPORT_CONTACT}} approved the server, the model provider, and where both run
- [ ] We checked every agent that uses it for the risky combination: untrusted content, sensitive data, and a way to send data out
- [ ] Results are limited to the fields and row counts that the agent needs

## Running it

- [ ] A remote server uses TLS and requires sign-in
- [ ] A local server runs in a sandbox with limited files and network
- [ ] Every call is logged to {{SIEM}}
- [ ] There are rate limits and timeouts
- [ ] We know how to turn it off, and we tried it

**Reviewed by:** _name_ · **Date:** _date_ · **Certify again by:** _date, 90 days at most for write access_
