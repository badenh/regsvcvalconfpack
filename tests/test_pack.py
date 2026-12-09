from pathlib import Path

import yaml

from regsvcvalconfpack.pack import BLOCKED_CONDITION, mutate_pack, parse_pack

SAMPLE = """\
Parameters: {}
Conditions:
  Existing: {Fn::Equals: ["a", "b"]}
Resources:
  RuleA:
    Type: AWS::Config::ConfigRule
    Properties:
      ConfigRuleName: rule-a
      Source: {Owner: AWS, SourceIdentifier: FOO}
  RuleB:
    Type: AWS::Config::ConfigRule
    Properties:
      ConfigRuleName: rule-b
      Source: {Owner: AWS, SourceIdentifier: BAR}
  NotARule:
    Type: AWS::IAM::Role
    Properties: {}
"""


def test_parse_pack_filters_config_rules():
    doc, rules = parse_pack(SAMPLE.encode())
    assert {r.logical_id for r in rules} == {"RuleA", "RuleB"}
    assert {r.source_identifier for r in rules} == {"FOO", "BAR"}


def test_mutate_pack_condition_mode_preserves_cfn_validity():
    doc, _ = parse_pack(SAMPLE.encode())
    out = mutate_pack(doc, {"RuleA": "unavailable in region"}, mode="condition", provenance={"x": 1})
    reparsed = yaml.safe_load(out)
    assert reparsed["Conditions"][BLOCKED_CONDITION] == {"Fn::Equals": ["disabled", "enabled"]}
    assert reparsed["Conditions"]["Existing"]  # not clobbered
    assert reparsed["Resources"]["RuleA"]["Condition"] == BLOCKED_CONDITION
    assert "Condition" not in reparsed["Resources"]["RuleB"]
    assert out.startswith("# regsvcvalconfpack:")


def test_mutate_pack_comment_mode():
    doc, _ = parse_pack(SAMPLE.encode())
    out = mutate_pack(doc, {"RuleA": "reason"}, mode="comment")
    assert "# RuleA:" in out or "#   RuleA:" in out
