#!/usr/bin/env python3
"""Convert the Sigma rules to Elastic (ES|QL) and CrowdStrike Falcon (CQL) queries.

Usage:
  python scripts/convert_detections.py            write the queries to build/queries/
  python scripts/convert_detections.py --check    convert, but write nothing
  python scripts/convert_detections.py --target elastic

A rule can be skipped with a reason, for example when Falcon does not have that log. A rule that
fails to convert, or that has no index in the Elastic pipeline, is an error.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from sigma.backends.crowdstrike import LogScaleBackend
from sigma.backends.elasticsearch import ESQLBackend
from sigma.collection import SigmaCollection
from sigma.exceptions import SigmaError, SigmaTransformationError
from sigma.pipelines.crowdstrike import crowdstrike_falcon_pipeline
from sigma.processing.pipeline import ProcessingPipeline

from common import ROOT

RULES = ROOT / "detections/rules"
PIPELINE = ROOT / "detections/pipelines/elastic-crowdstrike.yaml"
SUFFIXES = {"elastic": ".esql", "falcon": ".cql"}


class Skip(Exception):
    """The rule cannot work on this target, and that is expected."""


def to_elastic(rule: SigmaCollection) -> str:
    backend = ESQLBackend(ProcessingPipeline.from_yaml(PIPELINE.read_text(encoding="utf-8")))
    try:
        query = backend.convert(rule)[0]
    except SigmaTransformationError as exc:
        # The pipeline refuses fields that Elastic does not store in a usable form.
        raise Skip(str(exc).split(" in ")[0]) from exc
    if query.startswith("from * "):
        raise ValueError(f"its log source has no index in {PIPELINE.relative_to(ROOT).as_posix()}")
    return query


def to_falcon(rule: SigmaCollection) -> str:
    if rule.rules[0].logsource.category != "process_creation":
        raise Skip("Falcon has no endpoint event for this log source")
    return LogScaleBackend(crowdstrike_falcon_pipeline()).convert(rule)[0]


TARGETS = {"elastic": to_elastic, "falcon": to_falcon}


def convert(path: Path, target: str) -> tuple[str, str]:
    """Return a result (ok, skip, or FAIL), and the query or the reason."""
    try:
        rule = SigmaCollection.from_yaml(path.read_text(encoding="utf-8"))
        return "ok", TARGETS[target](rule)
    except Skip as exc:
        return "skip", str(exc)
    except (SigmaError, ValueError, NotImplementedError) as exc:
        return "FAIL", str(exc)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="write nothing")
    parser.add_argument("--target", choices=TARGETS, help="convert to one target only")
    parser.add_argument("--output", type=Path, default=ROOT / "build/queries")
    args = parser.parse_args()
    failed = 0
    for target in [args.target] if args.target else TARGETS:
        for path in sorted(p for p in RULES.rglob("*.yml") if not p.name.startswith("_")):
            name = path.relative_to(RULES)
            result, text = convert(path, target)
            failed += result == "FAIL"
            print(f"{result:<4} {target:<8} {name.as_posix()}{'' if result == 'ok' else ': ' + text}")
            if result == "ok" and not args.check:
                output = (args.output / target / name).with_suffix(SUFFIXES[target])
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text(text + "\n", encoding="utf-8")
    print(f"{failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
