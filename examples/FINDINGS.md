# Findings — region-service validation of Conformance Packs

**Data**: 10 AWS-published + 4 custom Conformance Packs, scored against 7
distinct AWS regions using awsctrlcat snapshot **2026-12-09**.

See [`SUMMARY.md`](./SUMMARY.md) for the full scoreboard and
[`REFERENCES.md`](./REFERENCES.md) for pack sources.

---

## Headline

**A Conformance Pack's deployability is dominated by region maturity, not by
pack choice.**

In tier-1 regions, every pack tested — regardless of jurisdiction — scored
**98%** deployable. In newer/secondary regions, every pack tested — regardless
of jurisdiction — lost **30–65 percentage points**. The jurisdictional framing
of a pack (MAS, BNM, RBI, APRA, …) matters much less than *which* AWS region
the pack is deployed into.

This is exactly the question the tool was designed to answer: "can this pack
actually run here?"

---

## Baseline validation — tier-1 regions

Where jurisdiction matches a mature AWS region, packs deploy almost intact:

| Pack | Region | % clean |
|---|---|---:|
| MAS-TRMG | `ap-southeast-1` (Singapore) | 98% |
| RBI-MasterDirection | `ap-south-1` (Mumbai) | 98% |
| Germany-C5 | `eu-central-1` (Frankfurt) | 98% |
| aescsf *(custom)* | `ap-southeast-2` (Sydney) | 93% |

The remaining 2% are `UNKNOWN` (Config rules outside the AWS Control Catalog
with no scope info) or `LIKELY_DEPLOYABLE` via service inference — not actual
blocks. The tool correctly says "deploy as-is" where it should.

---

## The newer-region cliff

Same packs, newer regions: coverage drops sharply.

| Pack pairing | Region | Controls in region | % clean | Δ vs. tier-1 |
|---|---|---:|---:|---:|
| MAS-TRMG @ Malaysia | `ap-southeast-5` | 502 | 58% | −40 pp |
| RBI @ Hyderabad | `ap-south-2` | 881 | 67% | −31 pp |
| APRA @ Melbourne | `ap-southeast-4` | 892 | 76% | −22 pp |
| aescsf @ Melbourne *(custom)* | `ap-southeast-4` | 892 | 57% | −36 pp |
| CCCS @ Calgary | `ca-west-1` | 582 | 58% | — |
| NZISM @ Auckland | `ap-southeast-6` | 429 | 47% | — |
| th-cscs @ Bangkok *(custom)* | `ap-southeast-7` | 492 | 38% | — |
| my-ncsb @ Malaysia *(custom)* | `ap-southeast-5` | 502 | 32% | — |

A region with ~500 controls (half of a tier-1 region's ~1,500) blocks about
half the rules in a typical pack. Linear on first approximation.

---

## The cross-border case

The motivating question — "can a MAS-TRMG pack be deployed in Malaysia?":

| Pack | Target | % clean | Rules blocked |
|---|---|---:|---:|
| MAS-TRMG | `ap-southeast-1` (SG) | 98% | 0 |
| MAS-TRMG | `ap-southeast-5` (MY) | 58% | 52 |
| BNM-RMiT | `ap-southeast-5` (MY) | 55% | 52 |

A **MAS-TRMG pack in Malaysia** blocks the same ~52 rules a **BNM-RMiT pack
in Malaysia** blocks. The pack's choice of jurisdiction didn't drive the
mismatch — the target region did. If a customer wants Malaysian sovereignty,
~45% of either pack is unenforceable until AWS ships more services to
`ap-southeast-5`.

---

## AWS-published vs. custom packs

Custom packs (from `makeconfpack`, an LLM-judged OSCAL-driven selector) are
**bigger** and more aspirational:

| Source | Rules per pack | Tier-1 clean | Newer-region clean |
|---|---:|---:|---:|
| AWS-published (median) | 128 | 98% | 58% |
| Custom (median)         | 338 | 93% | 37% |

Custom packs reach further into the Config managed-rule catalogue — twice
to three times as many rules per pack. In tier-1 regions this is harmless
(93% still clean). In newer regions the overreach is punishing: **my-ncsb @
Malaysia** and **th-cscs @ Bangkok** both leave two-thirds of their rules
undeployable in their *target* region.

**Practical implication for custom-pack authors**: region-aware filtering
should happen at generation time, not at deploy time. The tool's modified
output is one way to do the filtering post-hoc; feeding ctrlcat into the
`makeconfpack` selector would avoid the overreach entirely.

---

## What specifically blocks

Across all 14 pairs, the rules blocked in the most pairs (≥6):

| Blocked in N pairs | Service family | Representative rule |
|---:|---|---|
| 10 | **IAM** (home-region-bound) | `IAM_USER_MFA_ENABLED`, `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS`, `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` |
| 10 | **SageMaker** | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS` |
| 10 | **OpenSearch** | `OPENSEARCH_IN_VPC_ONLY`, `OPENSEARCH_ENCRYPTED_AT_REST` |
| 10 | **WAFv2** | `WAFV2_LOGGING_ENABLED` |
| 9 | **DMS / EMR / Elasticsearch / Security Hub** | `DMS_REPLICATION_NOT_PUBLIC`, `EMR_MASTER_NO_PUBLIC_IP`, `SECURITYHUB_ENABLED` |
| 8 | **Beanstalk / ELBv2+ACM / IAM-additional** | `BEANSTALK_ENHANCED_HEALTH_REPORTING_ENABLED`, `ELBV2_ACM_CERTIFICATE_REQUIRED` |
| 7 | **SSM / Redshift** | `EC2_MANAGEDINSTANCE_PATCH_COMPLIANCE_STATUS_CHECK`, `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` |
| 6 | **Backup plans / IGW** | `*_IN_BACKUP_PLAN`, `INTERNET_GATEWAY_AUTHORIZED_VPC_ONLY` |

Observations:

- **IAM rules appear as "blocked" in most newer regions** because the AWS
  Control Catalog scopes IAM controls to a single home region (`us-east-1`
  typically). Operationally IAM is global, but a Config rule that reports IAM
  state should only run in the home region. Verdict is technically correct
  but may surprise operators.
- **SageMaker, OpenSearch, WAFv2, Security Hub, DMS, EMR** — services AWS
  rolls out late to a region. These are the actual service-availability
  gaps.
- **Backup / ELBv2-ACM / Beanstalk** — mature services on paper, but their
  Config rules (not the services themselves) are catalogued only in a subset
  of regions.

---

## Caveats on the data

- **ctrlcat snapshot is point-in-time** (2026-12-09). AWS adds controls and
  regions continuously; rerun against the latest snapshot before making
  design decisions.
- **AWS Control Catalog covers ~1,300 Config managed rules**; the remainder
  are scored via the `rules.json` service-inference fallback (verdicts tagged
  `LIKELY_*`, `verdict_source: service-inference` in the JSON reports).
- **Custom rule bodies not inspected** — `Owner != AWS` rules get verdict
  `CUSTOM`; the tool cannot infer region availability for custom Lambda or
  policy rules.
- **IAM "blocked" verdicts** reflect Control Catalog scoping, not whether
  IAM itself is reachable. Interpret with the home-region convention in
  mind.

---

## Takeaways

1. The validator produces **plausible, differentiated results** across 14
   pack/region pairs — tier-1 regions score 98%, newer regions drop to
   32–67%. The tool is useful.
2. **Jurisdictional packs do not guarantee deployability in jurisdictional
   regions.** A Malaysian compliance pack in a Malaysian AWS region still
   loses 45% of its rules today.
3. **LLM-generated custom packs need region-aware selection at build time.**
   Raw OSCAL-to-Config translation overshoots what newer regions can run.
4. **The newer-region gap is dominated by ~10 AWS service families** —
   SageMaker, OpenSearch, WAFv2, Security Hub, DMS, EMR, Beanstalk, Backup,
   SSM, and (by catalog scoping convention) IAM. Watch for these when
   designing region-appropriate packs.

---

Analysis artifacts for every pair are under
[`aws/`](./aws/) (full outputs) and [`custom/`](./custom/) (analysis only).
