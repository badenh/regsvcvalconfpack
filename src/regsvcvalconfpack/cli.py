"""CLI entry point."""

from __future__ import annotations

import argparse
import hashlib
import sys
from datetime import datetime, timezone
from pathlib import Path

from . import __version__
from .datasrc import (
    DEFAULT_RELEASE_REPO,
    DEFAULT_SNAPSHOT_TAG,
    load_builder_rules,
    load_ctrlcat,
    read_input,
    resolve_bundle,
)
from .pack import mutate_pack, parse_pack
from .report import to_json, to_markdown
from .validator import summary, validate


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="regsvcvalconfpack",
        description=(
            "Region-service-aware validator for AWS Config Conformance Packs. "
            "Determines which rules in a Conformance Pack can actually be "
            "deployed in a target AWS region, and produces (1) an analysis "
            "report and (2) a modified Conformance Pack with blocked rules "
            "disabled."
        ),
    )
    p.add_argument("--input", required=True, help="Conformance Pack path or URL (YAML/JSON).")
    p.add_argument("--target", required=True, help="AWS region code (e.g. ap-southeast-5).")
    p.add_argument("--analysis", required=True, help="Output path for the analysis report.")
    p.add_argument(
        "--analysis-format",
        choices=["md", "json", "both"],
        default="both",
        help="Analysis output format (default: both). 'both' writes <analysis> and <analysis>.json.",
    )
    p.add_argument("--output", required=True, help="Output path for the modified Conformance Pack.")
    p.add_argument(
        "--mutation-mode",
        choices=["condition", "comment"],
        default="condition",
        help="How to disable blocked rules in the modified pack (default: condition).",
    )
    p.add_argument(
        "--bundle",
        default=None,
        help=(
            "Local path to a data bundle (.tar.gz or extracted data-bundle-* dir) "
            "containing snapshot/ and builder/. Overrides --snapshot-tag."
        ),
    )
    p.add_argument(
        "--snapshot-tag",
        default=DEFAULT_SNAPSHOT_TAG,
        help=(
            f"GitHub Release tag to fetch the data bundle from (default: "
            f"{DEFAULT_SNAPSHOT_TAG}). Use e.g. 'data-2026-12-29' to pin."
        ),
    )
    p.add_argument(
        "--release-repo",
        default=DEFAULT_RELEASE_REPO,
        help=f"Repo hosting the data-bundle releases (default: {DEFAULT_RELEASE_REPO}).",
    )
    p.add_argument(
        "--ctrlcat-snapshot",
        default=None,
        help=(
            "Advanced: point directly at a local awsctrlcat snapshot dir (or its "
            "data/ root). Bypasses the bundle fetch. Requires --builder-rules too."
        ),
    )
    p.add_argument(
        "--builder-rules",
        default=None,
        help=(
            "Advanced: point directly at a local awsconfpackrulelens-builder "
            "clone or rules.json. Used with --ctrlcat-snapshot."
        ),
    )
    p.add_argument(
        "--no-fallback",
        action="store_true",
        help="Disable service-inference fallback for rules outside the Control Catalog.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def _resolve_data_sources(args: argparse.Namespace) -> tuple[str, str, str]:
    """Return (snapshot_path, builder_rules_path, source_label)."""
    if args.ctrlcat_snapshot:
        if not args.builder_rules and not args.no_fallback:
            print(
                "warning: --ctrlcat-snapshot without --builder-rules; "
                "service-inference fallback disabled.",
                file=sys.stderr,
            )
        return args.ctrlcat_snapshot, args.builder_rules, f"local:{args.ctrlcat_snapshot}"

    bundle_dir = resolve_bundle(
        bundle=args.bundle,
        repo=args.release_repo,
        tag=args.snapshot_tag,
    )
    snapshot_path = str(bundle_dir / "snapshot")
    builder_rules_path = str(bundle_dir / "builder" / "rules.json")
    label = f"bundle:{bundle_dir.name}"
    return snapshot_path, builder_rules_path, label


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)

    content, source_label = read_input(args.input)
    input_sha256 = hashlib.sha256(content).hexdigest()

    doc, rules = parse_pack(content)

    snapshot_path, builder_rules_path, data_label = _resolve_data_sources(args)
    snapshot = load_ctrlcat(snapshot_path)
    builder_rules = None
    if builder_rules_path and not args.no_fallback:
        builder_rules = load_builder_rules(builder_rules_path)

    verdicts = validate(
        rules, snapshot, args.target,
        builder_rules=builder_rules,
        service_index=snapshot.service_index,
    )
    s = summary(verdicts)

    provenance = {
        "tool": "regsvcvalconfpack",
        "tool_version": __version__,
        "run_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "input": source_label,
        "input_sha256": input_sha256,
        "target_region": args.target,
        "ctrlcat_snapshot_date": snapshot.snapshot_date,
        "ctrlcat_sealed_at": snapshot.sealed_at,
        "ctrlcat_source": snapshot.source,
        "data_source": data_label,
        "mutation_mode": args.mutation_mode,
        "cli_args": {k: getattr(args, k) for k in vars(args)},
    }

    analysis_path = Path(args.analysis)
    analysis_path.parent.mkdir(parents=True, exist_ok=True)
    if args.analysis_format in ("md", "both"):
        md = to_markdown(verdicts, provenance, s)
        analysis_path.write_text(md)
    if args.analysis_format in ("json", "both"):
        js = to_json(verdicts, provenance, s)
        if args.analysis_format == "json":
            analysis_path.write_text(js)
        else:
            analysis_path.with_suffix(analysis_path.suffix + ".json").write_text(js)

    blocked = {
        v.logical_id: v.reason
        for v in verdicts
        if v.verdict in ("BLOCKED", "LIKELY_BLOCKED")
    }
    mutated = mutate_pack(doc, blocked, mode=args.mutation_mode, provenance=provenance)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(mutated)

    print(
        f"Analyzed {s['TOTAL']} rules against {args.target} "
        f"(ctrlcat {snapshot.snapshot_date}): "
        f"{s['DEPLOYABLE']} deployable, {s['BLOCKED']} blocked, "
        f"{s['LIKELY_DEPLOYABLE']} likely-deployable, "
        f"{s['LIKELY_BLOCKED']} likely-blocked, "
        f"{s['UNKNOWN']} unknown, {s['CUSTOM']} custom.",
        file=sys.stdout,
    )
    print(f"Analysis: {analysis_path}", file=sys.stdout)
    print(f"Modified pack: {output_path}", file=sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
