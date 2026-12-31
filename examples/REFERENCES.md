# References — pack sources

## AWS-published Conformance Packs

All from [`awslabs/aws-config-rules`](https://github.com/awslabs/aws-config-rules/tree/master/aws-config-conformance-packs) (Apache-2.0). Not modified.

### National / jurisdictional packs covered

Twenty-five packs across twelve jurisdictions. Each pack was scored against
every AWS region local to that jurisdiction; for the US every pack was
scored against all four US default regions (`us-east-1`, `us-east-2`,
`us-west-1`, `us-west-2`).

| Jurisdiction | Pack slug | Upstream file |
|---|---|---|
| Cambodia | `nbc-trmg` | `Operational-Best-Practices-for-NBC-TRMG.yaml` |
| South Korea | `kisms` | `Operational-Best-Practices-for-KISMS-cpack.yaml` |
| Singapore | `mas-trmg` | `Operational-Best-Practices-for-MAS-TRMG.yaml` |
| Singapore | `mas-notice-655` | `Operational-Best-Practices-for-MAS-Notice-655.yaml` |
| Singapore | `abs-ccigv2-material` | `Operational-Best-Practices-for-ABS-CCIGv2-Material.yaml` |
| Malaysia | `bnm-rmit` | `Operational-Best-Practices-for-BNM-RMiT.yaml` |
| India | `rbi` | `Operational-Best-Practices-for-RBI-MasterDirection.yaml` |
| India | `rbi-basic` | `Operational-Best-Practices-for-RBI-Basic-Cyber-Security-Framework.yaml` |
| Australia | `apra` | `Operational-Best-Practices-for-APRA-CPG-234.yaml` |
| Australia | `acsc-essential8` | `Operational-Best-Practices-for-ACSC-Essential8.yaml` |
| Australia | `acsc-ism-part1` | `Operational-Best-Practices-for-ACSC-ISM-Part1.yaml` |
| Australia | `acsc-ism-part2` | `Operational-Best-Practices-for-ACSC-ISM-Part2.yaml` |
| New Zealand | `nzism` | `Operational-Best-Practices-for-NZISM-Foundation.yaml` |
| New Zealand | `nzism-ext` | `Operational-Best-Practices-for-NZISM-Extension.yaml` |
| UK | `ncsc-caf` | `Operational-Best-Practices-for-NCSC-CAF.yaml` |
| UK | `ncsc-cloudsec` | `Operational-Best-Practices-for-NCSC-CloudSec-Principles.yaml` |
| Spain | `ccn-ens` | `Operational-Best-Practices-for-CCN-ENS-Medium.yaml` |
| Spain | `ccn-ens-high` | `Operational-Best-Practices-for-CCN-ENS-High.yaml` |
| Spain | `ccn-ens-low` | `Operational-Best-Practices-for-CCN-ENS-Low.yaml` |
| Germany | `germany-c5` | `Operational-Best-Practices-for-Germany-C5.yaml` |
| Canada | `cccs` | `Operational-Best-Practices-for-CCCS-Medium.yaml` |
| US | `ffiec` | `Operational-Best-Practices-for-FFIEC.yaml` |
| US | `hipaa` | `Operational-Best-Practices-for-HIPAA-Security.yaml` |
| US | `cisa` | `Operational-Best-Practices-for-CISA-Cyber-Essentials.yaml` |
| US | `nerc-cip` | `Operational-Best-Practices-for-NERC-CIP.yaml` |

Working copies under [`samples/`](../samples/).

### Jurisdictional packs not yet covered

The following AWS-published national packs are deferred — the home region is
a US GovCloud or there is no single home region:

- FedRAMP (all variants), CMMC-2.0-Level-1/2 — US federal, GovCloud regions
  (not in ctrlcat snapshot)
- NIST-* — globally applicable, no single home region

## Data sources (region ↔ control availability + rule scope)

| Dataset | Public face | Role |
|---|---|---|
| Snapshot `2026-12-29` | [awsctrlcatlens.com](https://awsctrlcatlens.com) | Region ↔ control availability (`region_index.json`), controls w/ aliases (`controls.json`), service ↔ controls (`service_index.json`) |
| `rules.json` | [confpackrulebase.com](https://confpackrulebase.com) | Fallback: rule `SourceIdentifier` → CFN scope → service namespace |

Both datasets are packaged into a data-bundle Release on this repository
(tag `data-<YYYY-MM-DD>`, plus a moving `data-latest`), so the tool can
fetch them anonymously without needing access to the upstream pipelines.
See the top-level [README](../README.md#data-sources) for details.
