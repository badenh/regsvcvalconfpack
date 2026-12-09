# Sample Conformance Packs

Sourced upstream from `awslabs/aws-config-rules` under
`aws-config-conformance-packs/` (Apache-2.0). Not modified.

## Jurisdictional pairings

These are the primary interest: a jurisdictional pack with a logically aligned
AWS region.

| Pack                                              | Jurisdiction | Target region       |
|---------------------------------------------------|--------------|---------------------|
| Operational-Best-Practices-for-MAS-TRMG.yaml      | Singapore    | `ap-southeast-1`    |
| Operational-Best-Practices-for-ABS-CCIGv2-Material.yaml | Singapore | `ap-southeast-1` |
| Operational-Best-Practices-for-BNM-RMiT.yaml      | Malaysia     | `ap-southeast-5`    |
| Operational-Best-Practices-for-ACSC-Essential8.yaml | Australia  | `ap-southeast-2`    |

> MAS-TRMG also deployed by Malaysian orgs is a known case study — pair it
> against `ap-southeast-5` to see jurisdiction vs. region mismatches.

## Global / any-region packs

Useful for secondary coverage checks across every region in the catalogue.

- Operational-Best-Practices-for-CIS.yaml
- Operational-Best-Practices-for-NIST-800-53-rev-5.yaml
