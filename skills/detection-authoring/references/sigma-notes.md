# Sigma notes

- The full format is in the [Sigma specification](https://github.com/SigmaHQ/sigma-specification).
- `id` is a new random UUID. Generate one with `python -c "import uuid; print(uuid.uuid4())"`.
- `status` starts at `experimental`, moves to `test` after two quiet weeks in production, and then to `stable`.
- `level` is `informational`, `low`, `medium`, `high`, or `critical`. Keep `critical` for things that should wake someone up.
- Tags use ATT&CK names: `attack.execution` and `attack.t1059.001`.

## ATT&CK changed in version 19

The Defense Evasion tactic was split in two in April 2026. Older rules and blog posts still use the old names.

| Old | New |
| --- | --- |
| `attack.defense-evasion` | `attack.stealth` or `attack.defense-impairment` |
| T1562.001 Disable or Modify Tools | T1685 |
| T1562.008 Disable or Modify Cloud Logs | T1685.002 |
| T1070.001 Clear Windows Event Logs | T1685.005 |

`scripts/validate.py` rejects IDs that are not current. The list is in `schemas/attack.json`.
