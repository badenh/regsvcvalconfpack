# Findings — region-service validation of Conformance Packs

**Data**: 32 AWS-published pairs (complete national × national-region
coverage, including US packs across two mature US regions) + 4 custom pack
pairs. Scored against ctrlcat snapshot **2026-12-29**.

See [`SUMMARY.md`](./SUMMARY.md) for per-jurisdiction tables and
[`REFERENCES.md`](./REFERENCES.md) for pack sources.

---

## Headline

**Deployability is determined by region maturity, not by pack jurisdiction.**

Across 36 pack/region combinations spanning 11 jurisdictions:

- **Primary national AWS region → 97–100% clean.** 22 pairs.
- **Secondary national AWS region (newer) → 32–76% clean.** 10 pairs.
- **Second mature US region (us-west-1) → identical to us-east-1.** 4 pairs.
- **Cross-border (pack designed for jurisdiction X deployed in jurisdiction Y) → 55–58% clean.**

A pack's compliance framing (MAS, BNM, RBI, APRA, …) is not what drives
deploy-time failures. What drives failures is whether the target AWS region
has shipped the services the rules depend on.

---

## Primary-region baseline — jurisdiction ≡ mature AWS region

In every jurisdiction's primary AWS region, every AWS-published national pack
scored ≥96%:

| Jurisdiction | Region | Packs | % clean range |
|---|---|---|---|
| Singapore | `ap-southeast-1` | MAS-TRMG, MAS-Notice-655, ABS-CCIGv2-Material | **97–98%** |
| India | `ap-south-1` (Mumbai) | RBI-MasterDirection, RBI-Basic | **98%** |
| Australia | `ap-southeast-2` (Sydney) | APRA-CPG-234, ACSC-Essential8, ACSC-ISM-1/2 | **96–100%** |
| UK | `eu-west-2` (London) | NCSC-CAF, NCSC-CloudSec-Principles | **98%** |
| Germany | `eu-central-1` (Frankfurt) | Germany-C5 | **98%** |
| Canada | `ca-central-1` (Montreal) | CCCS-Medium | **98%** |
| US | `us-east-1` / `us-west-1` | FFIEC, HIPAA-Security, CISA-Cyber-Essentials, NERC-CIP | **97–99%** |

The remaining 2–4% is `UNKNOWN` (rules outside the AWS Control Catalog with
no scope info) or `LIKELY_DEPLOYABLE` via service inference — not actual
blocks. The tool correctly says "deploy as-is" in every mature home region
tested.

---

## Secondary-region penalty — same jurisdiction, newer region

Nine of the ten jurisdictions studied have multiple AWS regions. Where a
jurisdiction's secondary (newer) region is tested with the same pack, the
drop is sharp and consistent:

| Jurisdiction | Primary → Secondary | Pack | Δ % clean |
|---|---|---|---:|
| India | `ap-south-1` → `ap-south-2` | RBI-MasterDirection | 98% → 67% (**−31 pp**) |
| India | `ap-south-1` → `ap-south-2` | RBI-Basic | 98% → 67% (**−31 pp**) |
| Australia | `ap-southeast-2` → `ap-southeast-4` | APRA-CPG-234 | 98% → 76% (**−22 pp**) |
| Australia | `ap-southeast-2` → `ap-southeast-4` | aescsf *(custom)* | 93% → 57% (**−36 pp**) |
| Canada | `ca-central-1` → `ca-west-1` | CCCS-Medium | 98% → 58% (**−40 pp**) |
| New Zealand | (no primary) → `ap-southeast-6` | NZISM-Foundation | — → 47% |
| New Zealand | (no primary) → `ap-southeast-6` | NZISM-Extension | — → 33% |
| Spain | (only region) → `eu-south-2` | CCN-ENS-Low/Medium/High | — → 62–64% |
| Thailand | (only region) → `ap-southeast-7` | th-cscs *(custom)* | — → 38% |

**Key observation**: the penalty is a property of the **target region**, not
the pack. The same ~30–40 point drop appears whether the pack is official or
custom, big or small. CCCS-Medium is 98% in Montreal but 58% in Calgary —
same pack, same rules.

---

## Mature-pair parity — us-east-1 vs. us-west-1

To isolate whether two *mature* regions in the same jurisdiction diverge, all
four US national packs were run against `us-east-1` and `us-west-1`:

| Pack | us-east-1 | us-west-1 | Δ |
|---|---:|---:|---:|
| FFIEC | 99% | 99% | 0 |
| HIPAA-Security | 97% | 97% | 0 |
| CISA-Cyber-Essentials | 98% | 98% | 0 |
| NERC-CIP | 98% | 98% | 0 |

**Identical.** Not just close — bit-for-bit the same Deploy / Block /
Unknown counts. Where both regions are mature, same-jurisdiction region
choice is irrelevant. The secondary-region penalty seen elsewhere is a
property of *newness*, not of being "the second region."

---

## Pack size doesn't change the % clean in a given region

The AWS Control Catalog covers a fixed subset of Config managed rules, and
the region gap is service-driven. Pack size determines *how many* rules are
blocked, not *what proportion*:

| Region | Pack | Size | % clean |
|---|---|---:|---:|
| `ap-southeast-5` (MY) | BNM-RMiT | 130 | 55% |
| `ap-southeast-5` (MY) | MAS-TRMG (cross-border) | 130 | 58% |
| `ap-southeast-5` (MY) | my-ncsb (custom) | 226 | 32% |
| `ap-south-2` (IN) | RBI-Basic | 111 | 67% |
| `ap-south-2` (IN) | RBI-MasterDirection | 123 | 67% |

Within a region, packs cluster near the same ratio.

Exception: **my-ncsb** scores notably worse in Malaysia than the two AWS-
published packs. The LLM-judged selector in `makeconfpack` reaches further
into the Config catalogue than AWS's own packs, so a larger share of the
selection falls into rules whose services haven't shipped to `ap-southeast-5`.
That's an argument for region-aware selection at pack-generation time, not
post-hoc.

---

## The cross-border case (motivating question)

**Can a Singapore-designed Conformance Pack be deployed in Malaysia?**

| Pack | Target | % clean | Rules blocked |
|---|---|---:|---:|
| MAS-TRMG | `ap-southeast-1` (SG) | 98% | 0 |
| MAS-TRMG | `ap-southeast-5` (MY) | 58% | 52 |
| BNM-RMiT | `ap-southeast-5` (MY) | 55% | 52 |

The pack's jurisdictional framing is irrelevant to the deploy outcome: a MAS
pack blocks the same ~52 rules in Malaysia as a BNM pack does. Both lose
≈45% of their intent to region-service gaps.

---

## Where the Spain pack bottoms out

CCN-ENS is interesting because Spain has only one AWS region (`eu-south-2`),
and the pack has three levels (Low / Medium / High):

| Pack | % clean |
|---|---:|
| CCN-ENS-Low | 64% |
| CCN-ENS-Medium | 62% |
| CCN-ENS-High | 62% |

More stringent levels do not materially increase the block rate. Whatever
~40% of each pack is blocked, it's the same services at each level —
confirming the "region gap, not pack gap" pattern.

---

## Top blocked rule families (across all 28 pairs)

Rules blocked in 6+ of the 28 pairs, grouped by service:

| Service family | Representative rule | # pairs blocked |
|---|---|---:|
| **IAM** (catalogued only at home region) | `IAM_USER_MFA_ENABLED`, `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS`, `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS`, `ROOT_ACCOUNT_MFA_ENABLED` | 10+ |
| **SageMaker** | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS`, `SAGEMAKER_ENDPOINT_CONFIGURATION_KMS_KEY_CONFIGURED` | 9+ |
| **OpenSearch / Elasticsearch** | `OPENSEARCH_IN_VPC_ONLY`, `OPENSEARCH_ENCRYPTED_AT_REST`, `OPENSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK`, `OPENSEARCH_LOGS_TO_CLOUDWATCH` | 9+ |
| **WAFv2** | `WAFV2_LOGGING_ENABLED` | 10 |
| **Security Hub** | `SECURITYHUB_ENABLED` | 9 |
| **DMS / EMR** | `DMS_REPLICATION_NOT_PUBLIC`, `EMR_MASTER_NO_PUBLIC_IP` | 9 |
| **Beanstalk** | `BEANSTALK_ENHANCED_HEALTH_REPORTING_ENABLED` | 8 |
| **ELBv2 + ACM** | `ELBV2_ACM_CERTIFICATE_REQUIRED` | 8 |
| **SSM Managed-instance** | `EC2_MANAGEDINSTANCE_PATCH_COMPLIANCE_STATUS_CHECK` | 7 |
| **Redshift** | `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` | 7 |
| **Backup plans** | `DYNAMODB_IN_BACKUP_PLAN`, `EBS_IN_BACKUP_PLAN`, `RDS_IN_BACKUP_PLAN` | 6 |

Interpretation:

- **IAM rules** are catalogued to a single home region (typically `us-east-1`).
  Operationally IAM is global, but Config rules reporting IAM state should only
  be configured in the home region. The "blocked" verdict is technically correct
  and operationally expected — but surprising if you aren't expecting it.
- **SageMaker, OpenSearch, WAFv2, Security Hub, DMS, EMR** — services AWS
  rolls out late to a region. These are genuine service-availability gaps.
- **Backup / ELBv2-ACM / Beanstalk** — services exist in the region, but their
  specific Config rules are catalogued only in a subset of regions.

---

## Caveats on the data

- **Point-in-time snapshot** (ctrlcat `2026-12-29`). AWS adds controls and
  regions continuously. Rerun before making procurement or design decisions.
- **AWS Control Catalog covers ~1,300 Config managed rules**; the remainder
  score via the `rules.json` service-inference fallback (`LIKELY_*` verdicts,
  `verdict_source: service-inference` in the JSON reports).
- **Custom rule bodies are not inspected** — `Owner != AWS` rules become
  `CUSTOM`; the tool cannot infer region availability for custom Lambda or
  policy rules.
- **IAM "blocked" verdicts** reflect Control Catalog scoping, not whether IAM
  itself is reachable in the region. Interpret with the home-region convention
  in mind.

---

## Takeaways

1. The validator produces plausible, differentiated, repeatable results
   across 28 combinations — **primary national regions 96–100% clean, newer
   regions 32–76%**. The tool is useful.
2. **National jurisdictional framing of a Conformance Pack does not
   guarantee it can be deployed in that jurisdiction's AWS region.** This is
   only true where the jurisdiction has a mature primary AWS region. Where
   jurisdictions have only a secondary region (`ap-southeast-5/6/7`,
   `ap-south-2`, `ap-southeast-4`, `ca-west-1`, `eu-south-2`), significant
   rule portions cannot deploy.
3. **The gap is a region-service property, not a pack-choice property.**
   Within a region, different packs score within a few points of each other.
4. **LLM-generated custom packs need region-aware selection at build time.**
   Raw OSCAL-to-Config translation overshoots what newer regions can run.
5. **~10 AWS service families drive the newer-region gap** — SageMaker,
   OpenSearch, WAFv2, Security Hub, DMS, EMR, Beanstalk, Backup, SSM, and
   (by catalog scoping convention) IAM.

---

Per-pair artifacts: [`aws/`](./aws/) (full: analysis + modified pack) and
[`custom/`](./custom/) (analysis only).
