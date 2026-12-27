#!/usr/bin/env python3
"""Rebuild schemas/attack.json from a release of MITRE ATT&CK for Enterprise.

Usage: python scripts/update_attack.py 20.2

Then run scripts/validate.py. It reports every rule and playbook that uses an ID
which the new release replaced.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request

from common import ROOT

SOURCE = "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/v{0}/enterprise-attack/enterprise-attack.json"


def build(objects: list[dict], version: str) -> dict:
    tactics = {}
    techniques = {}
    for item in objects:
        if item.get("revoked") or item.get("x_mitre_deprecated"):
            continue
        if item["type"] == "x-mitre-tactic":
            tactics[item["x_mitre_shortname"]] = item["external_references"][0]["external_id"]
        elif item["type"] == "attack-pattern":
            techniques[item["external_references"][0]["external_id"]] = {
                "name": item["name"],
                "tactics": sorted(phase["phase_name"] for phase in item["kill_chain_phases"]),
            }
    return {
        "source": f"MITRE ATT&CK for Enterprise v{version}. (c) The MITRE Corporation. See NOTICE.md.",
        "version": version,
        "tactics": dict(sorted(tactics.items())),
        "techniques": dict(sorted(techniques.items())),
    }


def dump(data: dict) -> str:
    """One technique per line, so that an update is easy to review."""
    rows = ",\n".join(f"    {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in data["techniques"].items())
    head = json.dumps({k: v for k, v in data.items() if k != "techniques"}, indent=2, ensure_ascii=False)
    return head[:-2] + ',\n  "techniques": {\n' + rows + "\n  }\n}\n"


def main() -> int:
    if len(sys.argv) != 2 or not re.fullmatch(r"\d+\.\d+", sys.argv[1]):
        print(__doc__, file=sys.stderr)
        return 2
    version = sys.argv[1]
    with urllib.request.urlopen(SOURCE.format(version), timeout=120) as response:
        data = build(json.load(response)["objects"], version)
    (ROOT / "schemas/attack.json").write_text(dump(data), encoding="utf-8")
    print(f"ATT&CK v{version}: {len(data['tactics'])} tactics, {len(data['techniques'])} techniques")
    return 0


if __name__ == "__main__":
    sys.exit(main())
