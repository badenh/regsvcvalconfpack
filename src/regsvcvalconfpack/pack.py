"""Conformance Pack parsing and mutation.

A Conformance Pack is a CloudFormation template (YAML or JSON) whose Resources
are `AWS::Config::ConfigRule` entries. The Config rule's `Source` block has
either:
  - `Owner: AWS` + `SourceIdentifier: <MANAGED_RULE_ID>` (managed), or
  - `Owner: CUSTOM_LAMBDA` / `CUSTOM_POLICY` (custom; not covered by catalog).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import yaml


@dataclass
class ConfigRuleRef:
    logical_id: str
    source_identifier: str | None
    owner: str | None
    config_rule_name: str | None
    resource: dict[str, Any] = field(repr=False, default_factory=dict)


def _get(d: Any, *path: str) -> Any:
    cur = d
    for k in path:
        if not isinstance(cur, dict):
            return None
        cur = cur.get(k)
    return cur


def parse_pack(content: bytes) -> tuple[dict[str, Any], list[ConfigRuleRef]]:
    text = content.decode("utf-8")
    doc = yaml.safe_load(text)
    if not isinstance(doc, dict):
        raise ValueError("Conformance Pack root must be a mapping")
    rules: list[ConfigRuleRef] = []
    for logical_id, res in (doc.get("Resources") or {}).items():
        if not isinstance(res, dict):
            continue
        if res.get("Type") != "AWS::Config::ConfigRule":
            continue
        props = res.get("Properties") or {}
        source = props.get("Source") or {}
        rules.append(
            ConfigRuleRef(
                logical_id=logical_id,
                source_identifier=source.get("SourceIdentifier"),
                owner=source.get("Owner"),
                config_rule_name=props.get("ConfigRuleName"),
                resource=res,
            )
        )
    return doc, rules


BLOCKED_CONDITION = "RegSvcValConfPackAlwaysFalse"


def mutate_pack(
    doc: dict[str, Any],
    blocked_logical_ids: dict[str, str],
    *,
    mode: str = "condition",
    provenance: dict[str, Any] | None = None,
) -> str:
    """Return YAML string with blocked rules disabled.

    mode="condition": inject a CFN Condition that evaluates to false and attach
      it to each blocked resource, preserving CFN validity. The reason is
      appended as a YAML comment above the resource.
    mode="comment": comment out the blocked resource entirely (not CFN-valid
      with a mixed-encoding YAML; still useful for human review).
    """
    if mode not in {"condition", "comment"}:
        raise ValueError(f"unknown mutation mode: {mode}")

    if mode == "condition" and blocked_logical_ids:
        conds = doc.setdefault("Conditions", {})
        # !Equals ["a","b"] -> false
        conds[BLOCKED_CONDITION] = {"Fn::Equals": ["disabled", "enabled"]}
        resources = doc.get("Resources") or {}
        for lid in blocked_logical_ids:
            res = resources.get(lid)
            if isinstance(res, dict):
                res["Condition"] = BLOCKED_CONDITION

    header_lines = ["# regsvcvalconfpack: modified Conformance Pack"]
    if provenance:
        for k, v in provenance.items():
            header_lines.append(f"# {k}: {v}")
    header_lines.append("#")
    if blocked_logical_ids:
        header_lines.append(f"# Blocked rules ({len(blocked_logical_ids)}):")
        for lid, reason in blocked_logical_ids.items():
            header_lines.append(f"#   - {lid}: {reason}")
    header_lines.append("")

    body = yaml.safe_dump(doc, sort_keys=False, width=200)

    if mode == "comment" and blocked_logical_ids:
        # Prefix lines of blocked resource blocks with `# `. Walk indentation.
        body = _comment_blocked_resources(body, set(blocked_logical_ids))

    return "\n".join(header_lines) + body


def _comment_blocked_resources(yaml_text: str, blocked: set[str]) -> str:
    """Comment-out top-level Resources.<id> blocks whose id is in `blocked`.

    Uses indentation-based block detection. The pack must have been dumped with
    safe_dump (two-space indent, no tabs)."""
    lines = yaml_text.splitlines()
    out: list[str] = []
    i = 0
    in_resources = False
    while i < len(lines):
        line = lines[i]
        stripped = line.lstrip()
        indent = len(line) - len(stripped)
        if indent == 0:
            in_resources = stripped.startswith("Resources:")
            out.append(line)
            i += 1
            continue
        if in_resources and indent == 2 and stripped.endswith(":"):
            name = stripped[:-1]
            if name in blocked:
                out.append(f"# {line}")
                i += 1
                while i < len(lines):
                    nxt = lines[i]
                    nxt_strip = nxt.lstrip()
                    nxt_indent = len(nxt) - len(nxt_strip)
                    if nxt_strip == "" or nxt_indent > 2:
                        out.append(f"# {nxt}" if nxt_strip else nxt)
                        i += 1
                    else:
                        break
                continue
        out.append(line)
        i += 1
    return "\n".join(out) + "\n"
