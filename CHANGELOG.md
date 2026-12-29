# Changelog

Changes to the template. In your private copy, clear this file and record changes to your SOC program instead.

## 0.3.0 (2026-12-29)

- Added `docs/audit-map.md`, which shows where the answers from a discovery audit go in this repository.
- Added PB-007 insider data theft and PB-008 attack on a fielded product.
- Added ten log sources, LS-020 to LS-029, and four contacts in `org-values.example.yaml`.
- Added notification obligations for US defense contracts, cleared contractors, and aviation.
- Added rules for CUI and export-controlled data, and for agents near anything that can hurt someone.

## 0.2.0 (2026-12-27)

- Added `stacks/elastic-crowdstrike/`: an optional setup for Elastic and CrowdStrike Falcon, with logging targets, a first set of prebuilt rules, and example settings for Claude Code.
- Added 11 detection rules, nine log sources, five skills, and three MCP server entries.
- Added `scripts/convert_detections.py`, which converts the rules to Elastic (ES|QL) and Falcon (CQL) queries.

## 0.1.0 (2026-12-26)

- First version.
