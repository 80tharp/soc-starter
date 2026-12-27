"""Helpers shared by the repository scripts."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PLACEHOLDER = re.compile(r"(?<!\$)\{\{([A-Z][A-Z0-9_]*)\}\}")
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".json", ".txt"}

# Document type -> (folder, ID prefix, default review cycle in days)
DOCUMENT_TYPES = {
    "program": ("program", "PRG", 180),
    "policy": ("policies", "POL", 365),
    "people-playbook": ("playbooks/people", "PB", 180),
    "agent-playbook": ("playbooks/agents", "APB", 90),
    "runbook": ("runbooks", "RB", 180),
    "hunt": ("hunts", "HNT", 365),
    "intel": ("intel", "INT", 90),
    "training": ("training", "TRN", 365),
}


class StringDateLoader(yaml.SafeLoader):
    """Loads YAML but keeps dates as text, so that schemas can check them."""


StringDateLoader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def load_yaml(text: str):
    return yaml.load(text, Loader=StringDateLoader)


def split_front_matter(text: str) -> tuple[dict | None, str]:
    """Return the metadata block and the body. The metadata is None if there is no block."""
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", text, re.DOTALL)
    if not match:
        return None, text
    data = load_yaml(match.group(1))
    return (data if isinstance(data, dict) else None), match.group(2)


def repo_files(root: Path = ROOT) -> list[Path]:
    """Files that Git tracks or would track, or every file when there is no Git."""
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        capture_output=True, text=True, encoding="utf-8",
    )
    if result.returncode == 0 and (root / ".git").exists():
        names = [name for name in result.stdout.split("\0") if name]
        paths = [root / name for name in names]
    else:
        paths = [p for p in root.rglob("*") if ".git" not in p.relative_to(root).parts]
    return sorted({p for p in paths if p.is_file() and not p.is_symlink()})


def text_files(root: Path = ROOT) -> list[Path]:
    return [
        p for p in repo_files(root)
        if p.suffix in TEXT_SUFFIXES or p.name == "CODEOWNERS"
    ]
