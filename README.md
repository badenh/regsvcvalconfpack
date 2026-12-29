# regsvcvalconfpack

A region-service-aware validator for AWS Config Conformance Packs.

Given a Conformance Pack and a target AWS region, determine which of its rules
can actually be deployed in that region, then produce:

1. An **analysis report** (Markdown + JSON) explaining every rule's verdict.
2. A **modified Conformance Pack** with blocked rules disabled in-place (CFN
   remains valid; blocked resources carry a `Condition` that evaluates false).

Motivating use case: can a *Malaysia TRMG* Conformance Pack actually be
deployed in `ap-southeast-5` (Malaysia)? Does a *MAS TRMG* pack deploy as-is
in Singapore (`ap-southeast-1`) vs. Malaysia?

---

## Data sources (not duplicated here)

This tool consumes data produced by sibling projects. It does not re-derive or
embed their datasets.

| Data | Source | Files consumed |
|---|---|---|
| Region ↔ control availability | [badenh/awsctrlcat](https://github.com/badenh/awsctrlcat) — updated daily | `data/latest.json` → `data/snapshots/<date>/{region_index,controls,region_metadata,service_index,manifest}.json` |
| Config managed-rule catalogue (fallback) | [badenh/awsconfpackrulelens-builder](https://github.com/badenh/awsconfpackrulelens-builder) | `dist/rules.json` (`scope_example` → CFN service namespace) |
| AWS-managed Conformance Pack catalogue (optional) | [badenh/awsconfpackrulelens-builder](https://github.com/badenh/awsconfpackrulelens-builder) | `dist/managed_packs.json` |

[awsctrlcatlens.com](https://awsctrlcatlens.com) is the browseable site for
the ctrlcat snapshots.

By default these are fetched from GitHub raw and cached under
`~/.cache/regsvcvalconfpack/`. Override with `REGSVCVALCONFPACK_CACHE`, or point
at local clones with `--ctrlcat-snapshot` / `--builder-rules`.

---

## Install

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
```

Python 3.10+. Dependencies: `PyYAML`, `requests`.

## Usage

```bash
regsvcvalconfpack \
  --input samples/Operational-Best-Practices-for-MAS-TRMG.yaml \
  --target ap-southeast-5 \
  --analysis out/mas-trmg-vs-malaysia.md \
  --output   out/mas-trmg-vs-malaysia.modified.yaml
```

`--input` may be a local path or an `https://` URL.

### All flags

| Flag | Required | Purpose |
|---|---|---|
| `--input` | yes | Conformance Pack path or URL (YAML/JSON) |
| `--target` | yes | AWS region code (e.g. `ap-southeast-5`) |
| `--analysis` | yes | Output path for the analysis report |
| `--analysis-format` | no | `md` \| `json` \| `both` (default: `both` → writes `<analysis>` and `<analysis>.json`) |
| `--output` | yes | Output path for the modified Conformance Pack |
| `--mutation-mode` | no | `condition` (default; CFN-valid) or `comment` (strips to YAML comments) |
| `--ctrlcat-snapshot` | no | Local awsctrlcat path (or `data/` root). Default: fetch latest from GitHub. |
| `--builder-rules` | no | Local awsconfpackrulelens-builder path (or `rules.json`). Default: fetch from GitHub. |
| `--no-fallback` | no | Disable the service-inference fallback for rules outside the Control Catalog. |

### Example output

```
Analyzed 130 rules against ap-southeast-5 (ctrlcat 2026-12-09):
71 deployable, 52 blocked, 5 likely-deployable, 0 likely-blocked, 2 unknown, 0 custom.
```

---

## How verdicts are reached

Every rule gets one verdict. Reports include the **source** so you can treat
hard-catalog hits differently from heuristics.

| Verdict | Meaning | Source |
|---|---|---|
| `DEPLOYABLE` | Underlying control is listed as available in the target region in the ctrlcat snapshot. | `catalog` |
| `BLOCKED` | Underlying control exists but is **not** in the target region. | `catalog` |
| `LIKELY_DEPLOYABLE` | Rule isn't in the Control Catalog, but ≥1 catalog control for the rule's inferred AWS service exists in the target region → service is reachable. Verify the specific managed rule with AWS. | `service-inference` |
| `LIKELY_BLOCKED` | Rule isn't in the Control Catalog and zero catalog controls for its inferred AWS service exist in the target region → service is likely unavailable. | `service-inference` |
| `UNKNOWN` | No catalog mapping and no scope info to infer a service. Verify manually. | — |
| `CUSTOM` | Rule's `Owner` is not `AWS` (custom Lambda or policy). Region availability depends on the customer deployment. | — |

Resolution order per rule:

1. Match `SourceIdentifier` against ctrlcat `controls[*].Aliases` and
   `controls[*].Implementation.Identifier` → look up `region_index[target]`.
2. If no match, look up `SourceIdentifier` in `rules.json`, read
   `scope_example.ComplianceResourceTypes[0]`, extract the CFN service
   namespace (`AWS::ACM::Certificate` → `acm`), consult ctrlcat
   `service_index.json` ∩ `region_index[target]`.
3. Otherwise `UNKNOWN`.

## How the modified pack is produced

- **`--mutation-mode condition`** (default, CloudFormation-valid): a
  `RegSvcValConfPackAlwaysFalse` Condition is injected (`Fn::Equals:
  ["disabled", "enabled"]` → false). Each blocked resource gets a `Condition:
  RegSvcValConfPackAlwaysFalse` attribute so it is skipped on deploy. Existing
  Conditions and per-rule parameter Conditions are preserved.
- **`--mutation-mode comment`**: blocked resource blocks are prefixed with
  `# ` for human review. The result is not deployable as-is; use only when you
  want the diff to be visually obvious.

Every output carries a provenance header (tool version, run timestamp, input
SHA-256, ctrlcat snapshot date, sealed-at, full CLI args). Diff-friendly.

---

## Provenance: what gets recorded

Both the analysis report and the modified pack include:

- `tool` + `tool_version`
- `run_at_utc`
- `input` (path or URL) + `input_sha256`
- `target_region`
- `ctrlcat_snapshot_date` + `ctrlcat_sealed_at` + `ctrlcat_source`
- `mutation_mode`
- Full `cli_args`

## Examples

Checked-in runs across 36 pack/region pairings live under [`examples/`](./examples/) — complete national × national-region coverage across 11 jurisdictions:

- [`examples/SUMMARY.md`](./examples/SUMMARY.md) — scoreboard of all 14 pairs
- [`examples/FINDINGS.md`](./examples/FINDINGS.md) — write-up of what the data shows
- [`examples/REFERENCES.md`](./examples/REFERENCES.md) — source URLs for each pack
- [`examples/aws/<pack>__<region>/`](./examples/aws/) — AWS-published packs (analysis + modified pack)
- [`examples/custom/<pack>__<region>/`](./examples/custom/) — custom packs from [`badenh/makeconfpack`](https://github.com/badenh/makeconfpack) (analysis only; pack bodies live in the source repo)

Headline: primary national regions score 96–100% clean; secondary/newer regions
(`ap-southeast-5/6/7`, `ap-south-2`, `ap-southeast-4`, `ca-west-1`, `eu-south-2`)
drop to 32–76% regardless of pack jurisdiction. The gap is a region-service
property, not a pack-choice property.

## Samples

See `samples/README.md`. Primary pairings:

| Pack | Target region |
|---|---|
| MAS-TRMG                      | `ap-southeast-1` (Singapore) |
| MAS-TRMG                      | `ap-southeast-5` (Malaysia — likely mismatches) |
| BNM-RMiT                      | `ap-southeast-5` (Malaysia) |
| ABS-CCIGv2-Material           | `ap-southeast-1` (Singapore) |
| ACSC-Essential8               | `ap-southeast-2` (Sydney) |
| CIS / NIST-800-53-rev-5       | any region (global packs) |

---

## Building and operating

### Build / dev

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
pip install pytest
pytest -q
```

### Point at local sibling clones (offline / pinned data)

```bash
regsvcvalconfpack \
  --input samples/Operational-Best-Practices-for-MAS-TRMG.yaml \
  --target ap-southeast-5 \
  --analysis out/analysis.md \
  --output out/modified.yaml \
  --ctrlcat-snapshot /path/to/awsctrlcat/data \
  --builder-rules    /path/to/awsconfpackrulelens-builder
```

The `--ctrlcat-snapshot` value may be either the `data/` directory (with
`latest.json`) or a specific `snapshots/<YYYY-MM-DD>` directory.

### Cache behaviour

- Remote fetches are cached in `~/.cache/regsvcvalconfpack/` for 24 hours
  (override via `REGSVCVALCONFPACK_CACHE`).
- To force a refresh, delete the cache directory.

### Known limitations

- The AWS Control Catalog covers ~1300 Config managed rules; some Config
  managed rules fall outside it and will fall through to service-inference or
  `UNKNOWN`. See per-rule `verdict_source` in the JSON report.
- Custom rules (`Owner != AWS`) are not inspected; always `CUSTOM`.
- Service inference uses the first `ComplianceResourceTypes` entry; multi-service
  rules will be judged by their primary resource.

## License

MIT.
