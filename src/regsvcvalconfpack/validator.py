"""Core validation: per-rule region deployability verdict.

Resolution tiers
----------------
1. Primary — AWS Control Catalog (via awsctrlcat snapshot):
   SourceIdentifier is matched against a control alias / Implementation.Identifier.
   If the control ARN is present in `region_index[target_region]`, verdict is
   DEPLOYABLE; otherwise BLOCKED. `verdict_source="catalog"`.

2. Fallback — service inference (via awsconfpackrulelens-builder `rules.json`):
   For rules outside the catalog, resolve the rule's scope to a CFN service
   namespace (e.g. `AWS::ACM::Certificate` -> `acm`). If at least one catalog
   control for that service is available in the target region, verdict is
   LIKELY_DEPLOYABLE; if zero controls for that service exist in the region,
   LIKELY_BLOCKED. `verdict_source="service-inference"`.

3. UNKNOWN — no mapping exists in either source.
4. CUSTOM — rule Owner is not AWS (custom Lambda / policy).
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from typing import Any

from .datasrc import CtrlCatSnapshot
from .pack import ConfigRuleRef

# Verdict values
DEPLOYABLE = "DEPLOYABLE"
BLOCKED = "BLOCKED"
LIKELY_DEPLOYABLE = "LIKELY_DEPLOYABLE"
LIKELY_BLOCKED = "LIKELY_BLOCKED"
UNKNOWN = "UNKNOWN"
CUSTOM = "CUSTOM"

# CFN service namespace to AWS Control Catalog service_index key overrides.
# Most are a lower-cased echo of the CFN middle segment; a few diverge.
_SERVICE_ALIASES = {
    "elasticloadbalancingv2": "elbv2",
    "elasticloadbalancing": "elb",
    "mq": "amazonmq",
    "cloudwatch": "cloudwatch",
    "logs": "cloudwatchlogs",
    "ec2": "ec2",
    "rds": "rds",
    "apigateway": "apigateway",
    "apigatewayv2": "apigatewayv2",
    "elasticsearch": "opensearch",
    "opensearchservice": "opensearch",
    "kinesisfirehose": "firehose",
    "secretsmanager": "secretsmanager",
}


@dataclass
class Verdict:
    logical_id: str
    config_rule_name: str | None
    source_identifier: str | None
    owner: str | None
    verdict: str
    reason: str
    control_arn: str | None = None
    verdict_source: str = "catalog"
    inferred_service: str | None = None
    evidence: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _service_from_scope(scope_example: dict[str, Any] | None) -> str | None:
    if not scope_example:
        return None
    types = scope_example.get("ComplianceResourceTypes") or []
    if not types:
        return None
    m = re.match(r"^AWS::([^:]+)::", types[0])
    if not m:
        return None
    raw = m.group(1).lower()
    return _SERVICE_ALIASES.get(raw, raw)


def _build_service_region_index(
    snapshot: CtrlCatSnapshot,
    service_index: dict[str, list[str]] | None,
) -> dict[str, dict[str, int]]:
    """Return {service: {region: n_controls_available}}."""
    if not service_index:
        return {}
    region_sets = {r: set(arns) for r, arns in snapshot.region_index.items()}
    out: dict[str, dict[str, int]] = {}
    for svc, arns in service_index.items():
        arn_set = set(arns)
        out[svc] = {r: len(arn_set & rs) for r, rs in region_sets.items()}
    return out


def validate(
    rules: list[ConfigRuleRef],
    snapshot: CtrlCatSnapshot,
    target_region: str,
    *,
    builder_rules: dict[str, Any] | None = None,
    service_index: dict[str, list[str]] | None = None,
) -> list[Verdict]:
    if target_region not in snapshot.region_index:
        raise ValueError(
            f"region {target_region!r} not present in ctrlcat snapshot "
            f"({snapshot.snapshot_date}). Known: {', '.join(snapshot.regions())}"
        )
    alias_map = snapshot.alias_to_arn()
    # Supplement alias map with Implementation.Identifier (more complete coverage).
    for c in snapshot.controls:
        impl = (c.get("Implementation") or {}).get("Identifier")
        arn = c.get("Arn")
        if impl and arn and impl not in alias_map:
            alias_map[impl] = arn

    region_set = set(snapshot.region_index[target_region])
    svc_regions = _build_service_region_index(snapshot, service_index)

    out: list[Verdict] = []
    for r in rules:
        if r.owner and r.owner != "AWS":
            out.append(
                Verdict(
                    r.logical_id, r.config_rule_name, r.source_identifier, r.owner,
                    CUSTOM,
                    f"Custom rule (Owner={r.owner}); region availability cannot be "
                    "inferred from AWS Control Catalog. Verify manually.",
                    verdict_source="none",
                )
            )
            continue
        sid = r.source_identifier
        if not sid:
            out.append(
                Verdict(
                    r.logical_id, r.config_rule_name, sid, r.owner,
                    UNKNOWN, "No SourceIdentifier on rule; cannot resolve to a control.",
                    verdict_source="none",
                )
            )
            continue
        arn = alias_map.get(sid)
        if arn:
            if arn in region_set:
                out.append(
                    Verdict(
                        r.logical_id, r.config_rule_name, sid, r.owner,
                        DEPLOYABLE,
                        f"Control {arn} available in {target_region} per ctrlcat "
                        f"snapshot {snapshot.snapshot_date}.",
                        control_arn=arn,
                        verdict_source="catalog",
                    )
                )
            else:
                out.append(
                    Verdict(
                        r.logical_id, r.config_rule_name, sid, r.owner,
                        BLOCKED,
                        f"Control {arn} not available in {target_region} per ctrlcat "
                        f"snapshot {snapshot.snapshot_date}.",
                        control_arn=arn,
                        verdict_source="catalog",
                    )
                )
            continue

        # Fallback: service inference via builder rules.json scope_example.
        svc = None
        if builder_rules and sid in builder_rules:
            svc = _service_from_scope(builder_rules[sid].get("scope_example"))
        if svc and svc in svc_regions:
            n_here = svc_regions[svc].get(target_region, 0)
            if n_here > 0:
                out.append(
                    Verdict(
                        r.logical_id, r.config_rule_name, sid, r.owner,
                        LIKELY_DEPLOYABLE,
                        f"SourceIdentifier {sid!r} not in Control Catalog; service "
                        f"{svc!r} inferred from scope has {n_here} catalog controls "
                        f"available in {target_region} — service is reachable. "
                        "Verify the specific managed rule availability with AWS.",
                        verdict_source="service-inference",
                        inferred_service=svc,
                        evidence={"catalog_controls_for_service_in_region": n_here},
                    )
                )
            else:
                out.append(
                    Verdict(
                        r.logical_id, r.config_rule_name, sid, r.owner,
                        LIKELY_BLOCKED,
                        f"SourceIdentifier {sid!r} not in Control Catalog; service "
                        f"{svc!r} inferred from scope has zero catalog controls in "
                        f"{target_region} — service likely unavailable there.",
                        verdict_source="service-inference",
                        inferred_service=svc,
                        evidence={"catalog_controls_for_service_in_region": 0},
                    )
                )
            continue

        out.append(
            Verdict(
                r.logical_id, r.config_rule_name, sid, r.owner,
                UNKNOWN,
                f"SourceIdentifier {sid!r} not in Control Catalog and no scope "
                "mapping available in builder rules.json. Verify manually.",
                verdict_source="none",
                inferred_service=svc,
            )
        )
    return out


def summary(verdicts: list[Verdict]) -> dict[str, int]:
    s: dict[str, int] = {
        DEPLOYABLE: 0, BLOCKED: 0,
        LIKELY_DEPLOYABLE: 0, LIKELY_BLOCKED: 0,
        UNKNOWN: 0, CUSTOM: 0,
    }
    for v in verdicts:
        s[v.verdict] = s.get(v.verdict, 0) + 1
    s["TOTAL"] = len(verdicts)
    return s
