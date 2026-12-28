#!/usr/bin/env python3
"""Check the structure, metadata, links, and registries of this repository.

Usage:
  python scripts/validate.py                 check everything
  python scripts/validate.py --fail-overdue  also fail when an approved document is overdue
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml
from jsonschema import Draft202012Validator

from common import (
    DOCUMENT_TYPES, PLACEHOLDER, ROOT, load_yaml, repo_files, split_front_matter, text_files,
)

# File types that hold evidence, malware, or secrets. .gitignore lists them too.
FORBIDDEN_SUFFIXES = {
    ".pcap", ".pcapng", ".evtx", ".dmp", ".mem", ".vmem", ".raw", ".e01", ".dd", ".vmdk",
    ".eml", ".msg", ".pst", ".ost", ".pem", ".key", ".pfx", ".p12", ".kdbx", ".jks",
}
FORBIDDEN_NAMES = {".env", "org-values.yaml", "id_rsa", "id_ed25519"}
NOT_A_REAL_VALUE = {"", "tbd", "todo", "n/a"}
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.DOTALL | re.MULTILINE)
SKILL_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SECRET_KEY = re.compile(r"token|secret|password|api[-_]?key|authorization", re.IGNORECASE)


def is_filled(value) -> bool:
    text = str(value or "").strip()
    return text.lower() not in NOT_A_REAL_VALUE and not PLACEHOLDER.search(text)


def heading_anchors(text: str) -> set[str]:
    """Anchors that GitHub creates for the headings in a Markdown file."""
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for line in FENCE.sub("", text).splitlines():
        match = re.match(r"#{1,6}\s+(.*?)\s*#*$", line)
        if not match:
            continue
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", match.group(1))
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        seen = counts.get(slug, 0)
        counts[slug] = seen + 1
        anchors.add(slug if seen == 0 else f"{slug}-{seen}")
    return anchors


class Checker:
    def __init__(self, root: Path = ROOT, today: dt.date | None = None):
        self.root = root
        self.today = today or dt.date.today()
        self.errors: list[str] = []
        self.overdue: list[str] = []
        self.documents: dict[str, dict] = {}
        self.techniques: dict[str, dict] = {}
        self.tactics: set[str] = set()
        self.actions: dict[str, dict] = {}
        self.servers: dict[str, dict] = {}
        self.agents: dict[str, dict] = {}
        self.skills: set[str] = set()
        self.log_sources: dict[str, dict] = {}

    def run(self) -> None:
        attack = json.loads((self.root / "schemas/attack.json").read_text(encoding="utf-8"))
        self.techniques, self.tactics = attack["techniques"], set(attack["tactics"])
        self.check_forbidden_files()
        self.check_placeholders()
        self.check_documents()
        self.check_links()
        self.check_skills()
        self.check_actions()
        self.check_mcp()
        self.check_agents()
        self.check_agent_playbooks()
        self.check_detections()
        self.check_stacks()

    # Helpers

    def error(self, where, message: str) -> None:
        if isinstance(where, Path):
            where = where.relative_to(self.root).as_posix()
        self.errors.append(f"{where}: {message}")

    def check_schema(self, name: str, data, where) -> bool:
        schema = json.loads((self.root / f"schemas/{name}.schema.json").read_text(encoding="utf-8"))
        problems = sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: list(map(str, e.path)))
        for problem in problems:
            place = ".".join(str(part) for part in problem.path)
            self.error(where, f"{place + ': ' if place else ''}{problem.message}")
        return not problems

    def load(self, relative: str, schema: str):
        path = self.root / relative
        if not path.exists():
            self.error(relative, "file is missing")
            return None
        try:
            data = load_yaml(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            self.error(relative, f"is not valid YAML: {exc}")
            return None
        return data if self.check_schema(schema, data, relative) else None

    def check_unique(self, items: list[dict], key: str, where: str) -> None:
        seen = set()
        for item in items:
            if item[key] in seen:
                self.error(where, f"{key} {item[key]} is used more than once")
            seen.add(item[key])

    def check_references(self, values, known, where, what: str) -> None:
        for value in values:
            if value not in known:
                self.error(where, f"{what} {value} does not exist")

    def note_if_overdue(self, where: str, last: str | None, days: int) -> None:
        try:
            due = dt.date.fromisoformat(last or "") + dt.timedelta(days=days)
        except ValueError:
            self.error(where, f"{last} is not a real date")
            return
        if due < self.today:
            self.overdue.append(f"{where}: review was due on {due}")

    # Checks

    def check_forbidden_files(self) -> None:
        for path in repo_files(self.root):
            if path.suffix.lower() in FORBIDDEN_SUFFIXES or path.name.lower() in FORBIDDEN_NAMES:
                self.error(path, "this kind of file must not be in Git. See docs/data-classification.md")

    def check_placeholders(self) -> None:
        declared = set(load_yaml((self.root / "org-values.example.yaml").read_text(encoding="utf-8")))
        for path in text_files(self.root):
            for name in sorted(set(PLACEHOLDER.findall(path.read_text(encoding="utf-8"))) - declared):
                self.error(path, f"placeholder {{{{{name}}}}} is not listed in org-values.example.yaml")

    def check_documents(self) -> None:
        tracked = set(repo_files(self.root))
        for doc_type, (folder, prefix, _) in DOCUMENT_TYPES.items():
            for path in sorted((self.root / folder).glob("*.md")):
                if path.name == "README.md" or path not in tracked:
                    continue
                text = path.read_text(encoding="utf-8")
                try:
                    meta, body = split_front_matter(text)
                except yaml.YAMLError as exc:
                    self.error(path, f"metadata is not valid YAML: {exc}")
                    continue
                if meta is None:
                    self.error(path, "has no metadata block at the top")
                    continue
                if not self.check_schema("document", meta, path):
                    continue
                if meta["type"] != doc_type:
                    self.error(path, f"type should be {doc_type} in this folder")
                if not meta["id"].startswith(f"{prefix}-"):
                    self.error(path, f"id should start with {prefix}-")
                if path.name.startswith("_"):
                    continue
                if meta["id"].endswith("-000"):
                    self.error(path, "number 000 is reserved for templates")
                if meta["id"] in self.documents:
                    self.error(path, f"id {meta['id']} is already used by {self.documents[meta['id']]['path']}")
                    continue
                if f"# {meta['title']}" not in body.splitlines():
                    self.error(path, "title does not match the first heading")
                self.documents[meta["id"]] = {**meta, "path": path.relative_to(self.root).as_posix()}
                if meta["status"] == "approved":
                    if not is_filled(meta["owner"]):
                        self.error(path, "is approved but has no owner")
                    if not meta["last_reviewed"]:
                        self.error(path, "is approved but has no last_reviewed date")
                    else:
                        where = path.relative_to(self.root).as_posix()
                        self.note_if_overdue(where, meta["last_reviewed"], meta["review_cycle_days"])
                    left = sorted(set(PLACEHOLDER.findall(text)))
                    if left:
                        self.error(path, f"is approved but still has placeholders: {', '.join(left)}")
        for doc in self.documents.values():
            self.check_references(doc.get("attack", []), self.techniques, doc["path"], "current ATT&CK technique")
            self.check_references(doc.get("runbooks", []), self.documents, doc["path"], "runbook")

    def check_links(self) -> None:
        for path in repo_files(self.root):
            if path.suffix != ".md":
                continue
            text = FENCE.sub("", path.read_text(encoding="utf-8"))
            for target in LINK.findall(text):
                if re.match(r"[a-z][a-z0-9+.-]*:", target, re.IGNORECASE):
                    continue
                name, _, anchor = unquote(target).partition("#")
                other = (path.parent / name).resolve() if name else path
                if not other.exists():
                    self.error(path, f"link to {target} is broken")
                elif anchor and other.suffix == ".md":
                    if anchor not in heading_anchors(other.read_text(encoding="utf-8")):
                        self.error(path, f"link to {target} points to a heading that does not exist")

    def check_skills(self) -> None:
        for folder in sorted(p for p in (self.root / "skills").iterdir() if p.is_dir()):
            path = folder / "SKILL.md"
            if not path.exists():
                self.error(folder, "has no SKILL.md")
                continue
            text = path.read_text(encoding="utf-8")
            try:
                meta, _ = split_front_matter(text)
            except yaml.YAMLError as exc:
                self.error(path, f"metadata is not valid YAML: {exc}")
                continue
            meta = meta or {}
            name, description = str(meta.get("name") or ""), str(meta.get("description") or "")
            self.skills.add(folder.name)
            if name != folder.name:
                self.error(path, "name must match the folder name")
            if not SKILL_NAME.match(name) or len(name) > 64:
                self.error(path, "name must be lowercase words joined by hyphens, 64 characters at most")
            if not 1 <= len(description) <= 1024:
                self.error(path, "description must have 1 to 1024 characters")
            if len(text.splitlines()) > 500:
                self.error(path, "has more than 500 lines. Move detail to references/")
            if not (self.root / ".claude/skills" / folder.name / "SKILL.md").exists():
                self.error(path, f"has no working link at .claude/skills/{folder.name}")

    def check_actions(self) -> None:
        data = self.load("agents/action-catalog.yaml", "actions")
        self.actions = data["actions"] if data else {}
        for name, action in self.actions.items():
            if action.get("runbook"):
                self.check_references([action["runbook"]], self.documents, f"agents/action-catalog.yaml: {name}", "runbook")

    def check_mcp(self) -> None:
        where = "mcp/registry.yaml"
        servers = (self.load(where, "mcp") or {}).get("servers") or []
        self.check_unique(servers, "id", where)
        self.check_unique(servers, "name", where)
        for server in servers:
            label = f"{where}: {server['id']}"
            self.servers[server["id"]] = server
            self.check_references(server["actions"], self.actions, label, "action")
            if not (self.root / server["doc"]).is_file():
                self.error(label, f"doc {server['doc']} does not exist")
            if server["status"] == "approved":
                for field in ("owner", "version", "last_certified"):
                    if not is_filled(server[field]):
                        self.error(label, f"is approved but {field} is not filled in")
                if server["last_certified"]:
                    self.note_if_overdue(label, server["last_certified"], 90 if server["access"] == "write" else 180)
        by_name = {server["name"]: server for server in servers}
        for path in repo_files(self.root):
            if path.name in (".mcp.json", "mcp.example.json"):
                self.check_mcp_config(path, by_name, must_be_approved=path.name == ".mcp.json")

    def check_mcp_config(self, path: Path, by_name: dict, must_be_approved: bool) -> None:
        try:
            config = json.loads(path.read_text(encoding="utf-8")).get("mcpServers", {})
        except (json.JSONDecodeError, AttributeError) as exc:
            self.error(path, f"is not a valid MCP configuration: {exc}")
            return
        for name, entry in config.items():
            server = by_name.get(name)
            if server is None:
                self.error(path, f"server {name} is not in mcp/registry.yaml")
            elif must_be_approved and server["status"] != "approved":
                self.error(path, f"server {name} is {server['status']}, not approved")
            for section in ("env", "headers"):
                for key, value in (entry.get(section) or {}).items():
                    if SECRET_KEY.search(key) and "${" not in str(value):
                        self.error(path, f"{name}.{section}.{key} must refer to an environment variable")

    def check_agents(self) -> None:
        where = "agents/registry.yaml"
        agents = (self.load(where, "agents") or {}).get("agents") or []
        self.check_unique(agents, "id", where)
        self.check_unique(agents, "name", where)
        self.check_unique(agents, "identity", where)
        for agent in agents:
            label = f"{where}: {agent['id']}"
            self.agents[agent["id"]] = agent
            live = agent["status"] in ("shadow", "active")
            self.check_references(agent["playbooks"], self.documents, label, "playbook")
            self.check_references(agent["skills"], self.skills, label, "skill")
            self.check_references(agent["actions"], self.actions, label, "action")
            self.check_references(agent["mcp_servers"], self.servers, label, "MCP server")
            for name in agent["actions"]:
                action = self.actions.get(name)
                if not action:
                    continue
                if action["approval"] == "people-only":
                    self.error(label, f"action {name} is for people only")
                elif agent["tier"] < action["min_tier"]:
                    self.error(label, f"action {name} needs tier {action['min_tier']}, but the agent is {agent['tier']}")
            servers = [self.servers[s] for s in agent["mcp_servers"] if s in self.servers]
            if servers:
                offered = {action for server in servers for action in server["actions"]}
                for name in sorted(set(agent["actions"]) - offered):
                    self.error(label, f"no MCP server of this agent offers the action {name}")
                for server in servers:
                    # A read-only agent may use a write server only for actions it is registered for.
                    extra = sorted(set(server["actions"]) - set(agent["actions"]))
                    if server["access"] == "write" and extra:
                        self.error(label, f"{server['id']} also gives the agent unregistered actions: {', '.join(extra)}")
            if not (self.root / agent["evals"]).is_file():
                self.error(label, f"evaluation file {agent['evals']} does not exist")
            else:
                evals = load_yaml((self.root / agent["evals"]).read_text(encoding="utf-8")) or {}
                kinds = {case.get("kind") for case in evals.get("cases") or []}
                if evals.get("agent") != agent["id"]:
                    self.error(label, f"{agent['evals']} is for a different agent")
                if "injection" not in kinds:
                    self.error(label, "evaluations have no injection case")
            if live:
                for server in servers:
                    if server["status"] != "approved":
                        self.error(label, f"is {agent['status']} but {server['id']} is not approved")
                for field in ("owner", "model"):
                    if not is_filled(agent[field]):
                        self.error(label, f"is {agent['status']} but {field} is not filled in")
            if agent["status"] == "active":
                for playbook in agent["playbooks"]:
                    if self.documents.get(playbook, {}).get("status") != "approved":
                        self.error(label, f"is active but {playbook} is not approved")
                if not agent["last_certified"]:
                    self.error(label, "is active but last_certified is not filled in")
                else:
                    self.note_if_overdue(label, agent["last_certified"], 90)

    def check_agent_playbooks(self) -> None:
        for doc in self.documents.values():
            if doc["type"] != "agent-playbook":
                continue
            if self.documents.get(doc["parent"], {}).get("type") != "people-playbook":
                self.error(doc["path"], f"parent {doc['parent']} is not a people playbook")
            self.check_references(doc["skills"], self.skills, doc["path"], "skill")
            self.check_references(doc["actions"], self.actions, doc["path"], "action")
            agent = self.agents.get(doc["agent"])
            if agent is None:
                self.error(doc["path"], f"agent {doc['agent']} is not in agents/registry.yaml")
                continue
            if doc["id"] not in agent["playbooks"]:
                self.error(doc["path"], f"{agent['id']} does not list this playbook in the registry")
            for name in sorted(set(doc["actions"]) - set(agent["actions"])):
                self.error(doc["path"], f"action {name} is not registered for {agent['id']}")

    def check_detections(self) -> None:
        catalog = "detections/catalog.yaml"
        rules = (self.load(catalog, "detections") or {}).get("rules") or []
        sources = (self.load("detections/log-sources.yaml", "log-sources") or {}).get("sources") or []
        self.check_unique(rules, "id", catalog)
        self.check_unique(rules, "rule", catalog)
        self.check_unique(sources, "id", "detections/log-sources.yaml")
        self.log_sources = by_source = {source["id"]: source for source in sources}
        by_rule = {rule["rule"]: rule for rule in rules}
        folder = self.root / "detections/rules"
        found = set()
        for path in sorted(folder.rglob("*.y*ml")):
            if path.name.startswith("_"):
                continue
            name = path.relative_to(folder).as_posix()
            found.add(name)
            if path.suffix != ".yml":
                self.error(path, "Sigma rules must end in .yml")
            try:
                rule = load_yaml(path.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                self.error(path, f"is not valid YAML: {exc}")
                continue
            if not (self.root / f"detections/tests/{path.stem}.yaml").exists():
                self.error(path, f"has no test at detections/tests/{path.stem}.yaml")
            if name not in by_rule:
                self.error(path, f"is not listed in {catalog}")
            elif str(rule.get("id")) != by_rule[name]["id"]:
                self.error(path, f"id is different from the one in {catalog}")
            self.check_attack_tags(path, rule.get("tags") or [])
        for name, entry in by_rule.items():
            label = f"{catalog}: {name}"
            if name not in found:
                self.error(label, "rule file does not exist")
            if self.documents.get(entry["playbook"], {}).get("type") != "people-playbook":
                self.error(label, f"playbook {entry['playbook']} does not exist")
            source = by_source.get(entry["log_source"])
            if source is None:
                self.error(label, f"log source {entry['log_source']} does not exist")
            if entry["state"] == "alerting":
                if not is_filled(entry["owner"]):
                    self.error(label, "is alerting but has no owner")
                if source and source["status"] != "active":
                    self.error(label, f"is alerting but {source['id']} is {source['status']}")

    def check_stacks(self) -> None:
        for folder in sorted(p for p in (self.root / "stacks").glob("*") if p.is_dir()):
            where = f"{folder.relative_to(self.root).as_posix()}/logging-targets.yaml"
            for target in (self.load(where, "stack-targets") or {}).get("targets") or []:
                self.check_references([target["log_source"]], self.log_sources, where, "log source")
            where = f"{folder.relative_to(self.root).as_posix()}/prebuilt-rules.yaml"
            rules = (self.load(where, "stack-prebuilt-rules") or {}).get("rules") or []
            self.check_unique(rules, "id", where)
            for rule in rules:
                label = f"{where}: {rule['name']}"
                self.check_references([rule["log_source"]], self.log_sources, label, "log source")
                if self.documents.get(rule["playbook"], {}).get("type") != "people-playbook":
                    self.error(label, f"playbook {rule['playbook']} does not exist")

    def check_attack_tags(self, path: Path, tags: list[str]) -> None:
        names = [tag.removeprefix("attack.") for tag in tags if tag.startswith("attack.")]
        techniques = {name.upper() for name in names if re.fullmatch(r"t\d{4}(\.\d{3})?", name)}
        tactics = {name for name in names if name in self.tactics}
        for name in names:
            if name.upper() not in techniques and name not in tactics and not re.fullmatch(r"[gs]\d{4}", name):
                self.error(path, f"tag attack.{name} is not a current ATT&CK tactic or technique")
        if not techniques:
            self.error(path, "has no ATT&CK technique tag")
        for technique in sorted(techniques):
            if technique not in self.techniques:
                self.error(path, f"{technique} is not a current ATT&CK technique. It may have been replaced")
            elif not tactics & set(self.techniques[technique]["tactics"]):
                options = " or ".join(self.techniques[technique]["tactics"])
                self.error(path, f"{technique} needs one of its tactics as a tag: {options}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fail-overdue", action="store_true", help="fail when a review is overdue")
    args = parser.parse_args()
    checker = Checker()
    checker.run()
    for line in checker.overdue:
        print(f"OVERDUE  {line}")
    for line in checker.errors:
        print(f"ERROR    {line}")
    failed = bool(checker.errors) or (args.fail_overdue and bool(checker.overdue))
    print(f"{len(checker.documents)} documents, {len(checker.errors)} errors, {len(checker.overdue)} overdue reviews")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
