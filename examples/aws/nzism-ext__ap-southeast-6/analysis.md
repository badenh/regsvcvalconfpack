# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T05:29:33+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-NZISM-Extension.yaml`
- **input_sha256**: `f9b86b966cd384f5d9523eaf4ecc7dc1eca97f0c123a2db07707646f6d424cdf`
- **target_region**: `ap-southeast-6`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-NZISM-Extension.yaml', 'target': 'ap-southeast-6', 'analysis': 'out/nzism-ext__ap-southeast-6.md', 'analysis_format': 'both', 'output': 'out/nzism-ext__ap-southeast-6.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 4 |
| BLOCKED | 8 |
| LIKELY_DEPLOYABLE | 0 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 0 |
| CUSTOM | 0 |
| TOTAL | 12 |

## BLOCKED (8)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AlbWafEnabled` | alb-waf-enabled | `ALB_WAF_ENABLED` | Control arn:aws:controlcatalog:::control/cbjkljv39xm9pnuitpntsm4xd not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ApiGwAssociatedWithWaf` | api-gw-associated-with-waf | `API_GW_ASSOCIATED_WITH_WAF` | Control arn:aws:controlcatalog:::control/6v5h4r1o0qmazty6uy4v641rg not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ApiGwCacheEnabledAndEncrypted` | api-gw-cache-enabled-and-encrypted | `API_GW_CACHE_ENABLED_AND_ENCRYPTED` | Control arn:aws:controlcatalog:::control/8yfgv1as4flg600mdijhjyq69 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `DynamodbInBackupPlan` | dynamodb-in-backup-plan | `DYNAMODB_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dm91qhaj7bjtyrovbq0szj49u not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EbsInBackupPlan` | ebs-in-backup-plan | `EBS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/129gcq7rggc9ej3wpxym6renr not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EfsInBackupPlan` | efs-in-backup-plan | `EFS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/d7tno6cknpf28fwxv732m7kou not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsInBackupPlan` | rds-in-backup-plan | `RDS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/65zs7yhokrozr3ejpr072fj2r not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `S3DefaultEncryptionKms` | s3-default-encryption-kms | `S3_DEFAULT_ENCRYPTION_KMS` | Control arn:aws:controlcatalog:::control/733aqnvt31s52f1avti1exmx2 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |

## DEPLOYABLE (4)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `RdsClusterMultiAzEnabled` | rds-cluster-multi-az-enabled | `RDS_CLUSTER_MULTI_AZ_ENABLED` | Control arn:aws:controlcatalog:::control/4riakbawonwv6y4kfjj1y0lsq available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsMultiAzSupport` | rds-multi-az-support | `RDS_MULTI_AZ_SUPPORT` | Control arn:aws:controlcatalog:::control/uoq8qmmfrrflt27ud1nb5cc7 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `S3BucketVersioningEnabled` | s3-bucket-versioning-enabled | `S3_BUCKET_VERSIONING_ENABLED` | Control arn:aws:controlcatalog:::control/e7pjiyz7qwijz4hvngvnsa61g available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `SnsEncryptedKms` | sns-encrypted-kms | `SNS_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/bn8ygh3zsy33drdeojmu09a4z available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
