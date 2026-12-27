#!/usr/bin/env python3
"""List placeholders such as {{ORG_NAME}}, or fill them in from org-values.yaml.

Usage:
  python scripts/placeholders.py list
  python scripts/placeholders.py fill           show what would change
  python scripts/placeholders.py fill --write   change the files
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

from common import PLACEHOLDER, ROOT, load_yaml, text_files


def find(root: Path = ROOT) -> dict[str, dict[Path, int]]:
    found: dict[str, dict[Path, int]] = defaultdict(dict)
    for path in text_files(root):
        for name in PLACEHOLDER.findall(path.read_text(encoding="utf-8")):
            found[name][path] = found[name].get(path, 0) + 1
    return found


def load_values(path: Path, known: set[str]) -> dict[str, str]:
    data = load_yaml(path.read_text(encoding="utf-8")) or {}
    values = {}
    for name, value in data.items():
        text = "" if value is None else str(value).strip()
        if name not in known:
            raise ValueError(f"{name} is not in org-values.example.yaml")
        # These would break the YAML files or Markdown tables that hold the placeholders.
        if any(char in text for char in '"\\|\n') or PLACEHOLDER.search(text):
            raise ValueError(f"{name} must not contain quotes, backslashes, pipes, line breaks, or placeholders")
        if text:
            values[name] = text
    return values


def fill(values: dict[str, str], write: bool, root: Path = ROOT) -> dict[Path, int]:
    changed = {}
    for path in text_files(root):
        text = path.read_bytes().decode("utf-8")
        count = sum(1 for name in PLACEHOLDER.findall(text) if name in values)
        if not count:
            continue
        changed[path] = count
        if write:
            new = PLACEHOLDER.sub(lambda m: values.get(m.group(1), m.group(0)), text)
            path.write_bytes(new.encode("utf-8"))
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    fill_parser = commands.add_parser("fill")
    fill_parser.add_argument("--values", type=Path, default=ROOT / "org-values.yaml")
    fill_parser.add_argument("--write", action="store_true", help="change the files")
    args = parser.parse_args()

    if args.command == "list":
        found = find()
        for name, files in sorted(found.items()):
            print(f"{name:22} {sum(files.values()):4} times in {len(files)} files")
        print(f"{len(found)} placeholders left")
        return 0

    if not args.values.exists():
        print(f"{args.values} does not exist. Copy org-values.example.yaml first.", file=sys.stderr)
        return 1
    known = set(load_yaml((ROOT / "org-values.example.yaml").read_text(encoding="utf-8")))
    try:
        values = load_values(args.values, known)
    except ValueError as exc:
        print(f"Cannot use {args.values.name}: {exc}", file=sys.stderr)
        return 1
    changed = fill(values, args.write)
    for path, count in changed.items():
        print(f"{path.relative_to(ROOT).as_posix()}: {count}")
    verb = "Changed" if args.write else "Would change"
    print(f"{verb} {sum(changed.values())} placeholders in {len(changed)} files")
    if changed and not args.write:
        print("Nothing was written. Add --write to apply.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
