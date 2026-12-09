"""Analysis report generation (Markdown + JSON)."""

from __future__ import annotations

import json
from typing import Any

from .validator import (
    BLOCKED,
    CUSTOM,
    DEPLOYABLE,
    LIKELY_BLOCKED,
    LIKELY_DEPLOYABLE,
    UNKNOWN,
    Verdict,
)


def to_json(
    verdicts: list[Verdict],
    provenance: dict[str, Any],
    summary: dict[str, int],
) -> str:
    payload = {
        "provenance": provenance,
        "summary": summary,
        "verdicts": [v.to_dict() for v in verdicts],
    }
    return json.dumps(payload, indent=2, sort_keys=False)


def to_markdown(
    verdicts: list[Verdict],
    provenance: dict[str, Any],
    summary: dict[str, int],
) -> str:
    lines: list[str] = []
    lines.append("# Conformance Pack Region Deployability Analysis")
    lines.append("")
    lines.append("## Provenance")
    lines.append("")
    for k, v in provenance.items():
        lines.append(f"- **{k}**: `{v}`")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| Verdict | Count |")
    lines.append("|---|---:|")
    for k in [DEPLOYABLE, BLOCKED, LIKELY_DEPLOYABLE, LIKELY_BLOCKED, UNKNOWN, CUSTOM, "TOTAL"]:
        lines.append(f"| {k} | {summary.get(k, 0)} |")
    lines.append("")

    for section in [BLOCKED, LIKELY_BLOCKED, UNKNOWN, CUSTOM, LIKELY_DEPLOYABLE, DEPLOYABLE]:
        subset = [v for v in verdicts if v.verdict == section]
        if not subset:
            continue
        lines.append(f"## {section} ({len(subset)})")
        lines.append("")
        lines.append("| Logical ID | Config Rule | SourceIdentifier | Reason |")
        lines.append("|---|---|---|---|")
        for v in subset:
            crn = v.config_rule_name or ""
            sid = v.source_identifier or ""
            reason = v.reason.replace("|", "\\|").replace("\n", " ")
            lines.append(f"| `{v.logical_id}` | {crn} | `{sid}` | {reason} |")
        lines.append("")

    return "\n".join(lines)
