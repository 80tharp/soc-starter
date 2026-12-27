"""Tests for scripts/convert_detections.py. Delete this file together with that script."""

import pytest

from convert_detections import convert

RULE = """title: Test
id: 6a1b0c9e-5a57-4d0c-9a55-0c4c3d6f3b11
logsource: {%s}
detection:
  selection: {%s}
  condition: selection
"""
PROCESS = "product: windows, category: process_creation"


@pytest.fixture
def rule(tmp_path):
    def create(logsource, selection):
        path = tmp_path / "rule.yml"
        path.write_text(RULE % (logsource, selection), encoding="utf-8")
        return path
    return create


def test_parent_process_uses_the_field_that_falcon_data_has(rule):
    result, query = convert(rule(PROCESS, "ParentImage|endswith: '\\winword.exe'"), "elastic")
    assert result == "ok"
    assert query.startswith("from logs-crowdstrike.fdr-*")
    assert '`process.parent.name`)=="winword.exe"' in query


def test_event_code_is_text(rule):
    result, query = convert(rule("product: windows, service: security", "EventID: 1102"), "elastic")
    assert result == "ok"
    assert '`event.code`=="1102"' in query


def test_unmapped_log_source_fails(rule):
    result, reason = convert(rule("product: example, service: audit", "action: delete"), "elastic")
    assert result == "FAIL"
    assert "no index" in reason


def test_unusable_field_is_skipped_with_a_reason(rule):
    result, reason = convert(rule("product: m365, service: audit", "Parameters|contains: ForwardTo"), "elastic")
    assert result == "skip"
    assert "prebuilt rule" in reason


def test_falcon_takes_only_endpoint_process_rules(rule):
    assert convert(rule(PROCESS, "Image|endswith: '\\evil.exe'"), "falcon")[0] == "ok"
    assert convert(rule("product: aws, service: cloudtrail", "eventName: StopLogging"), "falcon")[0] == "skip"
