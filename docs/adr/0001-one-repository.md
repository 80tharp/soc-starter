# 1. Keep the SOC program in one repository

**Status:** accepted · **Date:** 2026-12-26

## Context

A new SOC needs policies, playbooks, detections, and agent settings that refer to each other. Several repositories would allow finer access control, but they make links and reviews harder.

## Decision

Start with one repository. Use CODEOWNERS for review rights, IDs for links between documents, and automatic checks to keep the links true.

## Consequences

- Everyone with access can read everything. Restricted material needs its own repository from the start.
- One pull request can change a rule, its test, and its playbook together.
- [git-workflow.md](../git-workflow.md#when-to-split-the-repository) lists the signs that it is time to split.

---

_To record another decision, copy this file and use the next number._
