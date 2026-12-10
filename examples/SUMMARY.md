# Cross-sample summary

All runs use ctrlcat snapshot **2026-12-09** and awsconfpackrulelens-builder
`rules.json`. See [`FINDINGS.md`](./FINDINGS.md) for analysis and
[`REFERENCES.md`](./REFERENCES.md) for pack sources.

Verdict legend: `Deploy` = catalog match in region; `Block` = catalog match
not in region; `Likely-D` / `Likely-B` = service-inference fallback;
`Unknown` = no mapping available.

`% clean` = `(Deploy + Likely-D) / Total`.

## AWS-published packs

Source: [`awslabs/aws-config-rules`](https://github.com/awslabs/aws-config-rules/tree/master/aws-config-conformance-packs) (Apache-2.0).

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | Custom | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MAS-TRMG | `ap-southeast-1` (Singapore) | 130 | 123 | 0 | 5 | 0 | 2 | 0 | **98%** |
| MAS-TRMG | `ap-southeast-5` (Malaysia — cross-border) | 130 | 71 | 52 | 5 | 0 | 2 | 0 | **58%** |
| BNM-RMiT | `ap-southeast-5` (Malaysia) | 130 | 66 | 52 | 6 | 0 | 6 | 0 | **55%** |
| RBI-MasterDirection | `ap-south-1` (Mumbai) | 123 | 118 | 0 | 3 | 0 | 2 | 0 | **98%** |
| RBI-MasterDirection | `ap-south-2` (Hyderabad) | 123 | 79 | 39 | 3 | 0 | 2 | 0 | **67%** |
| APRA-CPG-234 | `ap-southeast-4` (Melbourne) | 130 | 93 | 28 | 6 | 0 | 3 | 0 | **76%** |
| NZISM-Foundation | `ap-southeast-6` (Auckland) | 91 | 40 | 46 | 3 | 0 | 2 | 0 | **47%** |
| CCN-ENS-Medium | `eu-south-2` (Spain) | 115 | 70 | 41 | 1 | 0 | 3 | 0 | **62%** |
| Germany-C5 | `eu-central-1` (Frankfurt) | 126 | 120 | 0 | 3 | 0 | 3 | 0 | **98%** |
| CCCS-Medium | `ca-west-1` (Calgary) | 130 | 69 | 52 | 6 | 0 | 3 | 0 | **58%** |

## Custom packs

Source: [`badenh/makeconfpack`](https://github.com/badenh/makeconfpack)
(private). Only analysis is checked in here; pack bodies live in their source
repo.

| Pack | Region | Total | Deploy | Block | Likely-D | Likely-B | Unknown | Custom | % clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| my-ncsb (NACSA NCSB v1.4) | `ap-southeast-5` (Malaysia) | 226 | 59 | 147 | 14 | 0 | 6 | 0 | **32%** |
| aescsf (AU Energy Sector CSF) | `ap-southeast-2` (Sydney) | 383 | 337 | 14 | 18 | 0 | 14 | 0 | **93%** |
| aescsf (AU Energy Sector CSF) | `ap-southeast-4` (Melbourne) | 383 | 200 | 151 | 18 | 0 | 14 | 0 | **57%** |
| th-cscs (TH CSCS) | `ap-southeast-7` (Bangkok) | 293 | 95 | 173 | 15 | 0 | 10 | 0 | **38%** |
