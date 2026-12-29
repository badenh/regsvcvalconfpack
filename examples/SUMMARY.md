# Cross-sample summary

All runs use ctrlcat snapshot **2026-12-29** and awsconfpackrulelens-builder
`rules.json`. See [`FINDINGS.md`](./FINDINGS.md) for analysis and
[`REFERENCES.md`](./REFERENCES.md) for pack sources.

Verdict legend: `Deploy` = catalog match in region; `Block` = catalog match
not in region; `Likely-D` / `Likely-B` = service-inference fallback;
`Unknown` = no mapping available.

`% clean` = `(Deploy + Likely-D) / Total`.

## AWS-published national packs — complete national-region coverage

Every national/jurisdictional AWS-published Conformance Pack is paired against
its home AWS region. Where a jurisdiction has multiple home regions, each is
included.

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
| BNM-RMiT | `ap-southeast-5` | 130 | 66 | 52 | 6 | 0 | 6 | **55%** |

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
| CCN-ENS-Low | `eu-south-2` | 113 | 71 | 39 | 1 | 0 | 2 | **64%** |
| CCN-ENS-Medium | `eu-south-2` | 115 | 70 | 41 | 1 | 0 | 3 | **62%** |
| CCN-ENS-High | `eu-south-2` | 117 | 71 | 41 | 1 | 0 | 4 | **62%** |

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

Two mature US regions tested. Results are **identical** across the pair for
every pack — full service parity between `us-east-1` and `us-west-1`.

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FFIEC | `us-east-1` | 122 | 115 | 0 | 6 | 0 | 1 | **99%** |
| FFIEC | `us-west-1` | 122 | 115 | 0 | 6 | 0 | 1 | **99%** |
| HIPAA-Security | `us-east-1` | 130 | 120 | 0 | 6 | 0 | 4 | **97%** |
| HIPAA-Security | `us-west-1` | 130 | 120 | 0 | 6 | 0 | 4 | **97%** |
| CISA-Cyber-Essentials | `us-east-1` | 130 | 123 | 0 | 4 | 0 | 3 | **98%** |
| CISA-Cyber-Essentials | `us-west-1` | 130 | 123 | 0 | 4 | 0 | 3 | **98%** |
| NERC-CIP | `us-east-1` | 62 | 60 | 0 | 1 | 0 | 1 | **98%** |
| NERC-CIP | `us-west-1` | 62 | 60 | 0 | 1 | 0 | 1 | **98%** |

### Cross-border study (Singapore pack in Malaysian region)

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MAS-TRMG | `ap-southeast-5` (Malaysia) | 130 | 71 | 52 | 5 | 0 | 2 | **58%** |

## Custom packs

Source: [`badenh/makeconfpack`](https://github.com/badenh/makeconfpack)
(private). Analysis only; pack bodies in source repo.

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| my-ncsb (NACSA NCSB v1.4) | `ap-southeast-5` (Malaysia) | 226 | 59 | 147 | 14 | 0 | 6 | **32%** |
| aescsf (AU Energy Sector CSF) | `ap-southeast-2` (Sydney) | 383 | 337 | 14 | 18 | 0 | 14 | **93%** |
| aescsf (AU Energy Sector CSF) | `ap-southeast-4` (Melbourne) | 383 | 200 | 151 | 18 | 0 | 14 | **57%** |
| th-cscs (TH CSCS) | `ap-southeast-7` (Bangkok) | 293 | 95 | 173 | 15 | 0 | 10 | **38%** |
