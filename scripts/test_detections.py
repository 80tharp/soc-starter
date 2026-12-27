#!/usr/bin/env python3
"""Run every Sigma rule against the sample events in detections/tests/.

Each test file has a `match` list, where every event must trigger the rule, and a
`no_match` list, where no event may trigger it.
"""

from __future__ import annotations

import json
import subprocess
import sys
import sysconfig
import tempfile
from pathlib import Path

from common import ROOT, load_yaml

RULES = ROOT / "detections/rules"
TESTS = ROOT / "detections/tests"


def sigma_command() -> str:
    """Prefer the sigma command from the same environment as this Python."""
    folder = Path(sysconfig.get_path("scripts"))
    for name in ("sigma", "sigma.exe"):
        if (folder / name).exists():
            return str(folder / name)
    return "sigma"


def matches(rule: Path, event: dict) -> bool:
    with tempfile.TemporaryDirectory() as folder:
        events = Path(folder) / "events.jsonl"
        events.write_text(json.dumps(event) + "\n", encoding="utf-8")
        result = subprocess.run(
            [sigma_command(), "match", "--ignore-logsource", "--quiet", "--fail-unsupported",
             "--output-format", "jsonl", "--events", str(events), str(rule)],
            capture_output=True, text=True, encoding="utf-8",
        )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())
    return bool(result.stdout.strip())


def check_rule(rule: Path, tests: Path = TESTS) -> list[str]:
    test_file = tests / f"{rule.stem}.yaml"
    if not test_file.exists():
        return [f"no test file {test_file.name}"]
    cases = load_yaml(test_file.read_text(encoding="utf-8")) or {}
    problems = []
    for key, expected in (("match", True), ("no_match", False)):
        events = cases.get(key) or []
        if not events:
            problems.append(f"{key} needs at least one event")
        for number, event in enumerate(events, start=1):
            try:
                actual = matches(rule, event)
            except RuntimeError as exc:
                problems.append(f"{key} event {number}: {exc}")
                continue
            if actual != expected:
                problems.append(f"{key} event {number}: the rule {'matched' if actual else 'did not match'}")
    return problems


def main() -> int:
    failed = 0
    rules = sorted(p for p in RULES.rglob("*.yml") if not p.name.startswith("_"))
    for rule in rules:
        problems = check_rule(rule)
        failed += bool(problems)
        print(f"{'FAIL' if problems else 'ok  '} {rule.relative_to(RULES).as_posix()}")
        for problem in problems:
            print(f"       {problem}")
    print(f"{len(rules)} rules, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
