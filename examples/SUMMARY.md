# Examples — per-pair scoreboard

Forty-four pack/region runs. All scored against ctrlcat snapshot
**2026-12-29** and awsconfpackrulelens-builder `rules.json`.

- Discussion: [`../analysis-writeup.md`](../analysis-writeup.md)
- Sources: [`REFERENCES.md`](./REFERENCES.md)

Verdict legend:

- `Deploy` — catalog match in region
- `Block` — catalog match, not in region
- `Likely-D` / `Likely-B` — service-inference fallback
- `Unknown` — no mapping available
- `% clean` = `(Deploy + Likely-D) / Total`

## AWS-published national packs — complete national-region coverage (36 pairs)

Grouped by jurisdiction. Where a jurisdiction has multiple AWS regions, each
is included. The US is run against all four of its default regions
(`us-east-1`, `us-east-2`, `us-west-1`, `us-west-2`) for every US pack — the
four columns scored bit-identically for each pack.

Source: [`awslabs/aws-config-rules`](https://github.com/awslabs/aws-config-rules/tree/master/aws-config-conformance-packs) (Apache-2.0).

### Singapore (SG)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MAS-TRMG | `ap-southeast-1` | 130 | 123 | 0 | 5 | 0 | 2 | **98%** |
| MAS-Notice-655 | `ap-southeast-1` | 68 | 60 | 0 | 6 | 0 | 2 | **97%** |
| ABS-CCIGv2-Material | `ap-southeast-1` | 129 | 119 | 0 | 6 | 0 | 4 | **97%** |

### Malaysia (MY)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BNM-RMiT | `ap-southeast-5` (Kuala Lumpur) | 130 | 66 | 52 | 6 | 0 | 6 | **55%** |

### Cambodia (KH) — no in-country AWS region

NBC-TRMG is the only AWS-published national pack whose home country has no
AWS region. Scored against three plausible "nearest region" deploy targets.

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| NBC-TRMG | `ap-southeast-1` (Singapore, default) | 130 | 120 | 0 | 6 | 0 | 4 | **97%** |
| NBC-TRMG | `ap-southeast-7` (Bangkok, opt-in) | 130 | 88 | 32 | 6 | 0 | 4 | **72%** |
| NBC-TRMG | `ap-southeast-5` (Kuala Lumpur, opt-in) | 130 | 67 | 53 | 6 | 0 | 4 | **56%** |

### South Korea (KR)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| KISMS (K-ISMS) | `ap-northeast-2` (Seoul) | 116 | 107 | 0 | 6 | 0 | 3 | **97%** |

### India (IN)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| RBI-MasterDirection | `ap-south-1` (Mumbai) | 123 | 118 | 0 | 3 | 0 | 2 | **98%** |
| RBI-MasterDirection | `ap-south-2` (Hyderabad) | 123 | 79 | 39 | 3 | 0 | 2 | **67%** |
| RBI-Basic-Cyber-Security-Framework | `ap-south-1` (Mumbai) | 111 | 105 | 0 | 4 | 0 | 2 | **98%** |
| RBI-Basic-Cyber-Security-Framework | `ap-south-2` (Hyderabad) | 111 | 70 | 35 | 4 | 0 | 2 | **67%** |

### Australia (AU)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| APRA-CPG-234 | `ap-southeast-2` (Sydney) | 130 | 121 | 0 | 6 | 0 | 3 | **98%** |
| APRA-CPG-234 | `ap-southeast-4` (Melbourne) | 130 | 93 | 28 | 6 | 0 | 3 | **76%** |
| ACSC-Essential8 | `ap-southeast-2` (Sydney) | 49 | 45 | 0 | 3 | 0 | 1 | **98%** |
| ACSC-ISM-Part1 | `ap-southeast-2` (Sydney) | 117 | 107 | 0 | 5 | 0 | 5 | **96%** |
| ACSC-ISM-Part2 | `ap-southeast-2` (Sydney) | 14 | 14 | 0 | 0 | 0 | 0 | **100%** |

### New Zealand (NZ)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| NZISM-Foundation | `ap-southeast-6` (Auckland) | 91 | 40 | 46 | 3 | 0 | 2 | **47%** |
| NZISM-Extension | `ap-southeast-6` (Auckland) | 12 | 4 | 8 | 0 | 0 | 0 | **33%** |

### United Kingdom (UK)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| NCSC-CAF | `eu-west-2` (London) | 123 | 115 | 0 | 5 | 0 | 3 | **98%** |
| NCSC-CloudSec-Principles | `eu-west-2` (London) | 127 | 118 | 0 | 7 | 0 | 2 | **98%** |

### Spain (ES)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| CCN-ENS-Low | `eu-south-2` (Zaragoza) | 113 | 71 | 39 | 1 | 0 | 2 | **64%** |
| CCN-ENS-Medium | `eu-south-2` (Zaragoza) | 115 | 70 | 41 | 1 | 0 | 3 | **62%** |
| CCN-ENS-High | `eu-south-2` (Zaragoza) | 117 | 71 | 41 | 1 | 0 | 4 | **62%** |

### Germany (DE)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Germany-C5 | `eu-central-1` (Frankfurt) | 126 | 120 | 0 | 3 | 0 | 3 | **98%** |

### Canada (CA)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| CCCS-Medium | `ca-central-1` (Montreal) | 130 | 121 | 0 | 6 | 0 | 3 | **98%** |
| CCCS-Medium | `ca-west-1` (Calgary) | 130 | 69 | 52 | 6 | 0 | 3 | **58%** |

### United States (US)

Four default regions, four national packs — sixteen runs — all **bit-identical**
per pack. The table shows one row per pack with the counts that applied to
every US default region tested.

| Pack | Regions | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FFIEC | `us-east-1`, `us-east-2`, `us-west-1`, `us-west-2` | 122 | 115 | 0 | 6 | 0 | 1 | **99%** |
| HIPAA-Security | `us-east-1`, `us-east-2`, `us-west-1`, `us-west-2` | 130 | 120 | 0 | 6 | 0 | 4 | **97%** |
| CISA-Cyber-Essentials | `us-east-1`, `us-east-2`, `us-west-1`, `us-west-2` | 130 | 123 | 0 | 4 | 0 | 3 | **98%** |
| NERC-CIP | `us-east-1`, `us-east-2`, `us-west-1`, `us-west-2` | 62 | 60 | 0 | 1 | 0 | 1 | **98%** |

### Cross-jurisdiction (not included in the writeup)

Kept for reference. A Singapore pack deployed into the Malaysian region loses
the same 52 rules that the native Malaysian pack loses — the gap is a
property of the target region, not the pack.

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MAS-TRMG | `ap-southeast-5` (Kuala Lumpur) | 130 | 71 | 52 | 5 | 0 | 2 | **58%** |

## Custom packs (4 pairs)

Generated by [`badenh/makeconfpack`](https://github.com/badenh/makeconfpack)
(private). Analysis checked in under [`custom/`](./custom/); pack bodies
remain in the source repo.

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| my-ncsb (NACSA NCSB v1.4) | `ap-southeast-5` (Kuala Lumpur) | 226 | 59 | 147 | 14 | 0 | 6 | **32%** |
| aescsf (AU Energy Sector CSF) | `ap-southeast-2` (Sydney) | 383 | 337 | 14 | 18 | 0 | 14 | **93%** |
| aescsf (AU Energy Sector CSF) | `ap-southeast-4` (Melbourne) | 383 | 200 | 151 | 18 | 0 | 14 | **57%** |
| th-cscs (TH CSCS) | `ap-southeast-7` (Bangkok) | 293 | 95 | 173 | 15 | 0 | 10 | **38%** |
