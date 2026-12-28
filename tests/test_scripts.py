"""Tests for the scripts. They build a small repository of their own, so they keep
passing after you replace the starter content."""

import datetime as dt
import shutil

import pytest
import yaml

import new
import placeholders
from common import ROOT
from test_detections import check_rule
from validate import Checker

DOC = """---
id: {id}
title: {title}
type: {type}
status: template
owner: "{{{{SOC_LEAD}}}}"
last_reviewed: null
review_cycle_days: 90
classification: internal
{extra}---

# {title}

Text
"""
RULE_ID = "6a1b0c9e-5a57-4d0c-9a55-0c4c3d6f3b11"
RULE = f"""title: Test
id: {RULE_ID}
tags: [attack.execution, attack.t1059.001]
logsource: {{product: windows, category: process_creation}}
detection:
  selection: {{Image|endswith: evil.exe}}
  condition: selection
"""


def write(root, name, content):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content if isinstance(content, str) else yaml.safe_dump(content), encoding="utf-8")
    return path


def edit(root, name, change):
    path = root / name
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(yaml.safe_dump(data), encoding="utf-8")


@pytest.fixture
def repo(tmp_path):
    shutil.copytree(ROOT / "schemas", tmp_path / "schemas")
    write(tmp_path, "org-values.example.yaml", {"SOC_LEAD": "", "ORG_NAME": ""})
    write(tmp_path, "runbooks/isolate.md", DOC.format(id="RB-001", title="Isolate", type="runbook", extra=""))
    write(tmp_path, "playbooks/people/malware.md", DOC.format(
        id="PB-001", title="Malware", type="people-playbook", extra="attack: [T1059.001]\nrunbooks: [RB-001]\n"))
    write(tmp_path, "playbooks/agents/triage.md", DOC.format(
        id="APB-001", title="Triage", type="agent-playbook",
        extra="parent: PB-001\nagent: AGT-001\nactions: [read]\nskills: [triage]\n"))
    write(tmp_path, "skills/triage/SKILL.md", "---\nname: triage\ndescription: Triage. Use for alerts.\n---\n\n# Triage\n")
    write(tmp_path, ".claude/skills/triage/SKILL.md", "linked")
    write(tmp_path, "agents/evals/a.yaml", {"agent": "AGT-001", "cases": [{"kind": "injection"}]})
    write(tmp_path, "agents/action-catalog.yaml", {"actions": {
        "read": {"description": "Read", "min_tier": "A0", "approval": "none"},
        "isolate": {"description": "Isolate", "min_tier": "A2", "approval": "human-approval", "runbook": "RB-001"},
        "erase": {"description": "Erase", "min_tier": "A3", "approval": "people-only"}}})
    write(tmp_path, "agents/registry.yaml", {"agents": [{
        "id": "AGT-001", "name": "triage", "purpose": "Triage", "owner": "SOC lead", "status": "proposed",
        "tier": "A1", "identity": "svc-a", "model": "m-1", "playbooks": ["APB-001"], "skills": ["triage"],
        "actions": ["read"], "mcp_servers": ["MCP-001"], "evals": "agents/evals/a.yaml", "last_certified": None}]})
    write(tmp_path, "mcp/servers/siem.md", "# SIEM\n")
    write(tmp_path, "mcp/registry.yaml", {"servers": [{
        "id": "MCP-001", "name": "siem", "purpose": "Search", "owner": "SOC lead", "status": "proposed",
        "transport": "http", "version": "1.0", "access": "read", "data": "internal", "allowed_tools": ["search"],
        "actions": ["read"], "credential": "vault", "untrusted_output": True, "doc": "mcp/servers/siem.md",
        "last_certified": None}]})
    write(tmp_path, "detections/rules/endpoint/evil.yml", RULE)
    write(tmp_path, "detections/tests/evil.yaml", {"match": [{"Image": "C:\\evil.exe"}], "no_match": [{"Image": "C:\\good.exe"}]})
    write(tmp_path, "detections/log-sources.yaml", {"sources": [{
        "id": "LS-001", "name": "Processes", "owner": "IT", "status": "planned", "priority": 1,
        "retention": "1y", "silent_after": "4h", "notes": ""}]})
    write(tmp_path, "detections/catalog.yaml", {"rules": [{
        "rule": "endpoint/evil.yml", "id": RULE_ID, "state": "proposed", "owner": "SOC lead",
        "log_source": "LS-001", "playbook": "PB-001"}]})
    return tmp_path


def check(root, today=dt.date(2026, 6, 1)):
    checker = Checker(root, today)
    checker.run()
    return checker


def assert_error(root, text):
    errors = check(root).errors
    assert any(text in error for error in errors), errors


def approve(root, reviewed="2026-05-01"):
    path = root / "runbooks/isolate.md"
    text = path.read_text().replace("status: template", "status: approved")
    path.write_text(text.replace("last_reviewed: null", f"last_reviewed: {reviewed}").replace("{{SOC_LEAD}}", "SOC lead"))
    return path


def first_agent(**changes):
    return lambda data: data["agents"][0].update(changes)


def first_server(**changes):
    return lambda data: data["servers"][0].update(changes)


def test_small_repository_is_valid(repo):
    assert check(repo).errors == []


# Documents

def test_approved_document_passes_when_complete(repo):
    approve(repo)
    result = check(repo)
    assert result.errors == [] and result.overdue == []


def test_approved_document_must_not_have_placeholders(repo):
    path = approve(repo)
    path.write_text(path.read_text() + "\nCall {{ORG_NAME}}\n")
    assert_error(repo, "still has placeholders: ORG_NAME")


def test_old_review_is_overdue_but_not_an_error(repo):
    approve(repo, "2025-01-01")
    result = check(repo)
    assert result.errors == [] and len(result.overdue) == 1


def test_impossible_date_is_an_error(repo):
    approve(repo, "2026-02-31")
    assert_error(repo, "not a real date")


def test_duplicate_id(repo):
    shutil.copy(repo / "runbooks/isolate.md", repo / "runbooks/copy.md")
    assert_error(repo, "RB-001 is already used")


def test_broken_link_and_anchor(repo):
    write(repo, "README.md", "[a](missing.md) [b](runbooks/isolate.md#nope) [c](runbooks/isolate.md#isolate)")
    errors = check(repo).errors
    assert len(errors) == 2


def test_undeclared_placeholder(repo):
    write(repo, "README.md", "{{UNKNOWN_NAME}} but not ${{ github.ref }}")
    assert_error(repo, "UNKNOWN_NAME")


@pytest.mark.parametrize("name", ["capture.pcap", "mail.eml", "server.key", ".env"])
def test_evidence_and_secret_files(repo, name):
    write(repo, name, "x")
    assert_error(repo, "must not be in Git")


# Agents and MCP

def test_action_above_the_tier(repo):
    edit(repo, "agents/registry.yaml", first_agent(actions=["read", "isolate"]))
    assert_error(repo, "isolate needs tier A2")


def test_people_only_action(repo):
    edit(repo, "agents/registry.yaml", first_agent(tier="A3", limits="none", actions=["read", "erase"]))
    assert_error(repo, "erase is for people only")


def test_tier_a3_needs_limits(repo):
    edit(repo, "agents/registry.yaml", first_agent(tier="A3"))
    assert_error(repo, "'limits' is a required property")


def test_write_server_must_not_add_hidden_access(repo):
    edit(repo, "mcp/registry.yaml", first_server(access="write", actions=["read", "isolate"]))
    assert_error(repo, "unregistered actions: isolate")


def test_running_agent_needs_approved_server(repo):
    edit(repo, "agents/registry.yaml", first_agent(status="shadow"))
    assert_error(repo, "MCP-001 is not approved")


def test_active_agent_needs_approved_playbook(repo):
    edit(repo, "agents/registry.yaml", first_agent(status="active", last_certified="2026-05-01"))
    assert_error(repo, "APB-001 is not approved")


def test_agent_needs_injection_case(repo):
    write(repo, "agents/evals/a.yaml", {"agent": "AGT-001", "cases": [{"kind": "benign"}]})
    assert_error(repo, "no injection case")


def test_all_tools_wildcard_is_rejected(repo):
    edit(repo, "mcp/registry.yaml", first_server(allowed_tools=["*"]))
    assert_error(repo, "allowed_tools")


def test_approved_server_needs_version(repo):
    edit(repo, "mcp/registry.yaml", first_server(status="approved", version="", last_certified="2026-05-01"))
    assert_error(repo, "version is not filled in")


def test_mcp_config(repo):
    write(repo, ".mcp.json", '{"mcpServers": {"siem": {"headers": {"Authorization": "Bearer abc"}}, "other": {}}}')
    errors = " ".join(check(repo).errors)
    assert "siem is proposed, not approved" in errors
    assert "must refer to an environment variable" in errors
    assert "other is not in mcp/registry.yaml" in errors


# Detections

def test_replaced_attack_technique(repo):
    path = repo / "detections/rules/endpoint/evil.yml"
    path.write_text(RULE.replace("t1059.001", "t1562.001"))
    assert_error(repo, "T1562.001 is not a current ATT&CK technique")


def test_replaced_attack_tactic(repo):
    path = repo / "detections/rules/endpoint/evil.yml"
    path.write_text(RULE.replace("attack.execution", "attack.defense-evasion"))
    assert_error(repo, "attack.defense-evasion is not a current")


def test_rule_missing_from_catalog(repo):
    write(repo, "detections/catalog.yaml", {"rules": []})
    assert_error(repo, "is not listed in detections/catalog.yaml")


def test_alerting_rule_needs_active_source(repo):
    edit(repo, "detections/catalog.yaml", lambda data: data["rules"][0].update(state="alerting"))
    assert_error(repo, "LS-001 is planned")


def test_detection_runner_reports_wrong_results(repo):
    rule = repo / "detections/rules/endpoint/evil.yml"
    assert check_rule(rule, repo / "detections/tests") == []
    write(repo, "detections/tests/evil.yaml", {"match": [{"Image": "good.exe"}], "no_match": [{"Image": "evil.exe"}]})
    assert len(check_rule(rule, repo / "detections/tests")) == 2


# Stacks

def write_stack(repo, log_source="LS-001", playbook="PB-001"):
    write(repo, "stacks/example/logging-targets.yaml", {"targets": [{
        "log_source": log_source, "step": 1, "use": "detect", "integration": "system", "data_streams": ["security"],
        "collect": "Everything", "prove_it": "Test it", "watch_out": "Nothing"}]})
    write(repo, "stacks/example/prebuilt-rules.yaml", {"rules": [{
        "id": RULE_ID, "name": "Test", "integration": "system", "log_source": "LS-001",
        "playbook": playbook, "noise": "low"}]})


def test_stack_is_valid(repo):
    write_stack(repo)
    assert check(repo).errors == []


def test_stack_references_must_exist(repo):
    write_stack(repo, log_source="LS-999", playbook="PB-999")
    errors = " ".join(check(repo).errors)
    assert "log source LS-999 does not exist" in errors
    assert "playbook PB-999 does not exist" in errors


def test_stack_mcp_example_is_checked(repo):
    write_stack(repo)
    write(repo, "stacks/example/mcp.example.json", '{"mcpServers": {"other": {}}}')
    assert_error(repo, "other is not in mcp/registry.yaml")


# Placeholders and scaffolding

def test_fill_changes_only_known_values(repo):
    values = placeholders.load_values(write(repo, "v.yaml", {"SOC_LEAD": "Head of SOC", "ORG_NAME": ""}), {"SOC_LEAD", "ORG_NAME"})
    path = write(repo, "README.md", "{{SOC_LEAD}} {{ORG_NAME}}")
    placeholders.fill(values, write=False, root=repo)
    assert "{{SOC_LEAD}}" in path.read_text()
    placeholders.fill(values, write=True, root=repo)
    assert path.read_text() == "Head of SOC {{ORG_NAME}}"
    assert check(repo).errors == []


@pytest.mark.parametrize("value", ['a "b"', "a|b", "a\nb", "{{ORG_NAME}}"])
def test_fill_rejects_values_that_break_files(repo, value):
    with pytest.raises(ValueError):
        placeholders.load_values(write(repo, "v.yaml", {"SOC_LEAD": value}), {"SOC_LEAD"})


def test_new_document_and_skill_are_valid(repo):
    path = new.new_document("runbook", "Revoke: OAuth grants", root=repo)
    assert "id: RB-002" in path.read_text() and path.name == "revoke-oauth-grants.md"
    new.new_skill("Cloud log review", root=repo)
    assert check(repo).errors == []
    with pytest.raises(FileExistsError):
        new.new_document("runbook", "Revoke: OAuth grants", root=repo)
