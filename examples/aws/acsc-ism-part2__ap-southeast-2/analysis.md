# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T05:29:32+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-ACSC-ISM-Part2.yaml`
- **input_sha256**: `e6430b78ed73114c8cc3b4af6c9680e493b991ee92235ca6e0d3473f561e34b9`
- **target_region**: `ap-southeast-2`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-ACSC-ISM-Part2.yaml', 'target': 'ap-southeast-2', 'analysis': 'out/acsc-ism-part2__ap-southeast-2.md', 'analysis_format': 'both', 'output': 'out/acsc-ism-part2__ap-southeast-2.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 14 |
| BLOCKED | 0 |
| LIKELY_DEPLOYABLE | 0 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 0 |
| CUSTOM | 0 |
| TOTAL | 14 |

## DEPLOYABLE (14)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AppMeshVirtualGatewayTLS1984` | appmesh-virtual-gateway-backend-defaults-tls-1984 | `APPMESH_VIRTUAL_GATEWAY_BACKEND_DEFAULTS_TLS` | Control arn:aws:controlcatalog:::control/8kagrmdepc48zlapbeac8l1h5 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `AppMeshVirtualNodeTLS1984` | appmesh-virtual-node-backend-defaults-tls-on-1984 | `APPMESH_VIRTUAL_NODE_BACKEND_DEFAULTS_TLS_ON` | Control arn:aws:controlcatalog:::control/eyoou6jxh11gmbm6bo37gsrvu available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `MSKInClusterNodeRequireTLS1984` | msk-in-cluster-node-require-tls-1984 | `MSK_IN_CLUSTER_NODE_REQUIRE_TLS` | Control arn:aws:controlcatalog:::control/ld3b6fk2215jn9op0jlk15e2 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RDSMySQLEncryptedTransit1984` | rds-mysql-instance-encrypted-in-transit-1984 | `RDS_MYSQL_INSTANCE_ENCRYPTED_IN_TRANSIT` | Control arn:aws:controlcatalog:::control/d602wz7kcxg00fpu11m9bh2nc available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RDSPostgresEncryptedTransit1984` | rds-postgres-instance-encrypted-in-transit-1984 | `RDS_POSTGRES_INSTANCE_ENCRYPTED_IN_TRANSIT` | Control arn:aws:controlcatalog:::control/4vc58ubu20z11wy1bea1lom9y available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EBSSnapshotPublicRestorable1985` | ebs-snapshot-public-restorable-check-1985 | `EBS_SNAPSHOT_PUBLIC_RESTORABLE_CHECK` | Control arn:aws:controlcatalog:::control/87qo8rsoettjrxjevmjqcw1tu available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketMFADelete1985` | s3-bucket-mfa-delete-enabled-1985 | `S3_BUCKET_MFA_DELETE_ENABLED` | Control arn:aws:controlcatalog:::control/a6g2i7ofxtvube2uu3z46lkls available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicReadProhibited1985` | s3-bucket-public-read-prohibited-1985 | `S3_BUCKET_PUBLIC_READ_PROHIBITED` | Control arn:aws:controlcatalog:::control/8sw3pbid15t9cbww8d2w2qwgf available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicWriteProhibited1985` | s3-bucket-public-write-prohibited-1985 | `S3_BUCKET_PUBLIC_WRITE_PROHIBITED` | Control arn:aws:controlcatalog:::control/9j9nwxj789d82sypnukhyyowy available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `AuroraResourcesInLogicallyAirGappedVault1985` | aurora-resources-in-logically-air-gapped-vault-1985 | `AURORA_RESOURCES_IN_LOGICALLY_AIR_GAPPED_VAULT` | Control arn:aws:controlcatalog:::control/c9mbjk1r8vt30r6y7mabocvlw available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EBSResourcesInLogicallyAirGappedVault1985` | ebs-resources-in-logically-air-gapped-vault-1985 | `EBS_RESOURCES_IN_LOGICALLY_AIR_GAPPED_VAULT` | Control arn:aws:controlcatalog:::control/5ao4e0mwkmssrou940zp6dwpn available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EC2ResourcesInLogicallyAirGappedVault1985` | ec2-resources-in-logically-air-gapped-vault-1985 | `EC2_RESOURCES_IN_LOGICALLY_AIR_GAPPED_VAULT` | Control arn:aws:controlcatalog:::control/ddxbnp5bt3mx4fa36q32u0cn5 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EFSResourcesInLogicallyAirGappedVault1985` | efs-resources-in-logically-air-gapped-vault-1985 | `EFS_RESOURCES_IN_LOGICALLY_AIR_GAPPED_VAULT` | Control arn:aws:controlcatalog:::control/b59mrft77jolzg42ezypsvn2x available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3ResourcesInLogicallyAirGappedVault1985` | s3-resources-in-logically-air-gapped-vault-1985 | `S3_RESOURCES_IN_LOGICALLY_AIR_GAPPED_VAULT` | Control arn:aws:controlcatalog:::control/3ve8sh8swao71ne555flmcqrw available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
