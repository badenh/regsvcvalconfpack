# regsvcvalconfpack

A region-service-aware validator for [AWS Config Conformance Packs](https://docs.aws.amazon.com/config/latest/developerguide/conformance-packs.html).

Given a Conformance Pack and a target AWS region, determine which of its rules
can actually be deployed in that region, then produce:

1. An **analysis report** (Markdown + JSON) explaining every rule's verdict.
2. A **modified Conformance Pack** with blocked rules disabled in-place (CFN
   remains valid; blocked resources carry a `Condition` that evaluates false).

For the "why this matters" write-up — with the full cross-jurisdiction
scoreboard, the default- vs. opt-in region cliff, and the US four-region
parity finding — see [`aws-config-conformance-pack-region-service-analysis.md`](./aws-config-conformance-pack-region-service-analysis.md).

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
  --target ap-southeast-1 \
  --analysis out/analysis.md \
  --output out/modified.yaml
```

`--input` may be a local path or an `https://` URL.

By default the tool fetches a snapshot bundle from this repository's GitHub
Releases (tag `data-latest`), caches it under `~/.cache/regsvcvalconfpack/`,
and uses it to score the pack. No credentials needed for a public repository.

### Flags

| Flag | Purpose |
|---|---|
| `--input` | Conformance Pack path or URL (YAML/JSON). Required. |
| `--target` | AWS region code, e.g. `ap-southeast-5`. Required. |
| `--analysis` | Output path for the analysis report. Required. |
| `--output` | Output path for the modified Conformance Pack. Required. |
| `--analysis-format` | `md` \| `json` \| `both` (default: `both`). |
| `--mutation-mode` | `condition` (default; CFN-valid) or `comment` (strips to YAML comments). |
| `--snapshot-tag` | GitHub Release tag to fetch (default: `data-latest`). Pin with e.g. `data-2026-12-29`. |
| `--release-repo` | Repo hosting the bundle releases (default: `badenh/regsvcvalconfpack`). |
| `--bundle` | Local `.tar.gz` or extracted `data-bundle-*` dir. Bypasses remote fetch. |
| `--ctrlcat-snapshot` | Advanced: direct path to a raw awsctrlcat snapshot dir. Requires `--builder-rules`. |
| `--builder-rules` | Advanced: direct path to a `rules.json` or awsconfpackrulelens-builder clone. |
| `--no-fallback` | Disable service-inference fallback for rules outside the Control Catalog. |

### Example output

```
Analyzed 130 rules against ap-southeast-1 (ctrlcat 2026-12-29):
123 deployable, 0 blocked, 5 likely-deployable, 0 likely-blocked, 2 unknown, 0 custom.
```

---

## How verdicts are reached

Every rule gets one verdict. Reports tag the verdict's **source** so you can
treat hard-catalog hits differently from heuristics.

| Verdict | Meaning | Source |
|---|---|---|
| `DEPLOYABLE` | Underlying control is listed as available in the target region in the Control Catalog snapshot. | `catalog` |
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
SHA-256, ctrlcat snapshot date, sealed-at, full CLI args). Deliberately diff-friendly.

---

## Data sources

This tool does not duplicate upstream data. It consumes periodic snapshot
bundles that package these sources:

| Data | Source | Role |
|---|---|---|
| Region ↔ control availability | [awsctrlcatlens.com](https://awsctrlcatlens.com) (built by `badenh/awsctrlcat`) | `region_index.json`, `controls.json`, `service_index.json`, `region_metadata.json`, `manifest.json` |
| Config managed-rule catalogue (service-inference fallback) | [confpackrulebase.com](https://confpackrulebase.com) (built by `badenh/awsconfpackrulelens`) | `rules.json` — rule `SourceIdentifier` → CFN scope → service namespace |

The upstream builder repositories are private. To decouple the public tool
from private pipelines, a maintainer periodically bundles the required JSONs
into a tarball and publishes it as a GitHub Release asset on this repository
(tag `data-<YYYY-MM-DD>`, plus a moving `data-latest`). Anyone can then
anonymously fetch and use the bundle.

Each bundle includes a `provenance.json` with source commit SHAs and build
time, so a given analysis can be re-run identically against a specific
snapshot.

---

## Examples

Forty-four checked-in pack/region runs using AWS published Conformance Packs live under [`examples/`](./examples/):

- [`examples/SUMMARY.md`](./examples/SUMMARY.md) — scoreboard grouped by jurisdiction
- [`examples/REFERENCES.md`](./examples/REFERENCES.md) — upstream pack sources
- [`examples/aws/<pack>__<region>/`](./examples/aws/) — 44 AWS-published pack/region runs (analysis + modified pack)

**Headline results**: in a jurisdiction's AWS default region(s), AWS-published national
packs score **96–100%** clean. In opt-in / newer regions (`ap-southeast-4/5/6/7`,
`ap-south-2`, `ca-west-1`, `eu-south-2`), coverage drops to **32–76%**
regardless of pack. The four US default regions (`us-east-1/2`, `us-west-1/2`)
score **identically** — bit-for-bit — confirming the gap is a *newness*
property of the region, not a *secondariness* property.

See [`aws-config-conformance-pack-region-service-analysis.md`](./aws-config-conformance-pack-region-service-analysis.md) for the full discussion.

## Samples

Working copies of the AWS-published packs used in the examples are under
[`samples/`](./samples/). See `samples/README.md` for jurisdiction/region
pairings.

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

### Run with a specific pinned bundle

```bash
regsvcvalconfpack \
  --input samples/Operational-Best-Practices-for-MAS-TRMG.yaml \
  --target ap-southeast-1 \
  --analysis out/analysis.md \
  --output   out/modified.yaml \
  --snapshot-tag data-2026-12-29
```

### Run with a local bundle (offline)

```bash
regsvcvalconfpack \
  --input samples/Operational-Best-Practices-for-MAS-TRMG.yaml \
  --target ap-southeast-1 \
  --analysis out/analysis.md \
  --output out/modified.yaml \
  --bundle /path/to/data-bundle-2026-12-29.tar.gz
```

### Run against raw upstream clones (maintainer path)

```bash
regsvcvalconfpack \
  --input samples/Operational-Best-Practices-for-MAS-TRMG.yaml \
  --target ap-southeast-1 \
  --analysis out/analysis.md \
  --output out/modified.yaml \
  --ctrlcat-snapshot /path/to/awsctrlcat/data \
  --builder-rules /path/to/awsconfpackrulelens-builder
```

The `--ctrlcat-snapshot` value may be either the `data/` directory (with
`latest.json`) or a specific `snapshots/<YYYY-MM-DD>` directory.

### Cache behaviour

- Fetched release bundles are cached under
  `~/.cache/regsvcvalconfpack/bundles/<tag>/`.
- Override the cache root with the `REGSVCVALCONFPACK_CACHE` env var.
- To force a refresh, delete the cache directory.

### Known limitations

- The AWS Control Catalog covers ~1,300 of the ~1,700 Config managed rules;
  rules outside the catalogue fall through to service-inference or `UNKNOWN`.
  See per-rule `verdict_source` in the JSON output.
- Custom rules (`Owner != AWS`) are not inspected; always `CUSTOM`.
- Service inference uses the first `ComplianceResourceTypes` entry; multi-service
  rules are judged by their primary resource.

## Attribution

This tool and its analyses would not exist without the data produced
upstream.

- **AWS Config Conformance Packs** used in `samples/` and `examples/aws/` are
  reproduced from [`awslabs/aws-config-rules`](https://github.com/awslabs/aws-config-rules/tree/master/aws-config-conformance-packs),
  Apache-2.0 licensed by Amazon Web Services. They are not modified in
  `samples/`; the `modified.yaml` artefacts in `examples/aws/` are
  CloudFormation-compatible transforms produced by this tool and carry a
  provenance header pointing to the original.
- **Region ↔ control availability** data comes from
  [awsctrlcatlens.com](https://awsctrlcatlens.com) (built by `badenh/awsctrlcat`).
- **Config managed-rule scope catalogue** comes from
  [confpackrulebase.com](https://confpackrulebase.com) (built by
  `badenh/awsconfpackrulelens-builder`).
- The code of this tool was drafted with assistance from
  [Claude](https://claude.com); design choices, data interpretation and
  writing are the author's.

## Feedback & Support

`regsvcvalconfpack` is developed by Baden Hughes, an independent security tooling & compliance engineer.

For functional bugs/features, raise an issue in this repo.

For issues with AWS Config Conformance Packs, either raise an issue [in their repo](https://github.com/awslabs/aws-config-rules/), or push it forward via your AWS customer/partner solution architect.

[Look me up](https://www.linkedin.com/in/badenhughes) if you want to chat about these kinds of things  or [get in touch](https://connect.badenhughes.com).

## License

MIT — see [`LICENSE`](./LICENSE).

The MIT license applies to the `regsvcvalconfpack` source code, documentation,
and the generated analyses under `examples/`. 

Upstream Conformance Pack
content retained in `samples/` remains under its original Apache-2.0 license.

Copyright © 2026 Baden Hughes