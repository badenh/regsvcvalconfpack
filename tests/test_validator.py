from regsvcvalconfpack.datasrc import CtrlCatSnapshot
from regsvcvalconfpack.pack import ConfigRuleRef
from regsvcvalconfpack.validator import (
    BLOCKED,
    CUSTOM,
    DEPLOYABLE,
    LIKELY_BLOCKED,
    LIKELY_DEPLOYABLE,
    UNKNOWN,
    summary,
    validate,
)

ARN_A = "arn:aws:controlcatalog:::control/aaa"
ARN_B = "arn:aws:controlcatalog:::control/bbb"


def _snap():
    return CtrlCatSnapshot(
        snapshot_date="2026-12-09",
        sealed_at="2026-12-09T00:00:00+00:00",
        region_index={
            "ap-southeast-1": [ARN_A, ARN_B],
            "ap-southeast-5": [ARN_A],
        },
        region_metadata=[],
        controls=[
            {"Arn": ARN_A, "Aliases": ["FOO"], "Implementation": {"Identifier": "FOO"}},
            {"Arn": ARN_B, "Aliases": [], "Implementation": {"Identifier": "BAR"}},
        ],
        manifest={},
        source="test",
        service_index={"acm": [ARN_A], "ec2": [ARN_B]},
    )


def _rule(lid, sid, owner="AWS"):
    return ConfigRuleRef(logical_id=lid, source_identifier=sid, owner=owner, config_rule_name=lid)


def test_catalog_deployable_and_blocked():
    rules = [_rule("A", "FOO"), _rule("B", "BAR")]
    v = validate(rules, _snap(), "ap-southeast-5")
    assert v[0].verdict == DEPLOYABLE and v[0].control_arn == ARN_A
    assert v[1].verdict == BLOCKED and v[1].control_arn == ARN_B


def test_custom_rule():
    v = validate([_rule("C", None, owner="CUSTOM_LAMBDA")], _snap(), "ap-southeast-5")
    assert v[0].verdict == CUSTOM


def test_fallback_service_inference_likely_deployable():
    rules = [_rule("X", "UNKNOWN_RULE")]
    builder = {"UNKNOWN_RULE": {"scope_example": {"ComplianceResourceTypes": ["AWS::ACM::Certificate"]}}}
    snap = _snap()
    v = validate(rules, snap, "ap-southeast-5", builder_rules=builder, service_index=snap.service_index)
    assert v[0].verdict == LIKELY_DEPLOYABLE
    assert v[0].inferred_service == "acm"


def test_fallback_service_inference_likely_blocked():
    rules = [_rule("X", "UNKNOWN_RULE")]
    builder = {"UNKNOWN_RULE": {"scope_example": {"ComplianceResourceTypes": ["AWS::EC2::Instance"]}}}
    snap = _snap()
    # ec2 service only has ARN_B which is NOT in ap-southeast-5
    v = validate(rules, snap, "ap-southeast-5", builder_rules=builder, service_index=snap.service_index)
    assert v[0].verdict == LIKELY_BLOCKED


def test_fallback_unknown():
    rules = [_rule("X", "NEVER_HEARD_OF")]
    v = validate(rules, _snap(), "ap-southeast-5", builder_rules={}, service_index=_snap().service_index)
    assert v[0].verdict == UNKNOWN


def test_unknown_region_raises():
    import pytest
    with pytest.raises(ValueError):
        validate([_rule("A", "FOO")], _snap(), "atlantis-1")


def test_summary_totals():
    rules = [_rule("A", "FOO"), _rule("B", "BAR"), _rule("C", "NONE")]
    s = summary(validate(rules, _snap(), "ap-southeast-5"))
    assert s["TOTAL"] == 3
    assert s[DEPLOYABLE] + s[BLOCKED] + s[UNKNOWN] == 3
