# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T06:08:54+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-NERC-CIP.yaml`
- **input_sha256**: `a777afba7bb2c9cc32b1c764502655f1f13322caef9dd307fde29b508ef7aafb`
- **target_region**: `us-west-2`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-NERC-CIP.yaml', 'target': 'us-west-2', 'analysis': 'out/nerc-cip__us-west-2.md', 'analysis_format': 'both', 'output': 'out/nerc-cip__us-west-2.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 60 |
| BLOCKED | 0 |
| LIKELY_DEPLOYABLE | 1 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 1 |
| CUSTOM | 0 |
| TOTAL | 62 |

## UNKNOWN (1)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (1)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `RedshiftClusterConfigurationCheck` | redshift-cluster-configuration-check | `REDSHIFT_CLUSTER_CONFIGURATION_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_CONFIGURATION_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 37 catalog controls available in us-west-2 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (60)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AcmCertificateExpirationCheck` | acm-certificate-expiration-check | `ACM_CERTIFICATE_EXPIRATION_CHECK` | Control arn:aws:controlcatalog:::control/a6kwsgw65ayxiqg7dhzbz2n7w available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpDropInvalidHeaderEnabled` | alb-http-drop-invalid-header-enabled | `ALB_HTTP_DROP_INVALID_HEADER_ENABLED` | Control arn:aws:controlcatalog:::control/3zmcr7k70jd9p67y5h1gksa26 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpToHttpsRedirectionCheck` | alb-http-to-https-redirection-check | `ALB_HTTP_TO_HTTPS_REDIRECTION_CHECK` | Control arn:aws:controlcatalog:::control/al4qqb9eufjozqgn8bbxxwg1p available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwCacheEnabledAndEncrypted` | api-gw-cache-enabled-and-encrypted | `API_GW_CACHE_ENABLED_AND_ENCRYPTED` | Control arn:aws:controlcatalog:::control/8yfgv1as4flg600mdijhjyq69 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailEncryptionEnabled` | cloud-trail-encryption-enabled | `CLOUD_TRAIL_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/b5uo2i5cg3b32u00h3fx6fbrt available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `CloudwatchLogGroupEncrypted` | cloudwatch-log-group-encrypted | `CLOUDWATCH_LOG_GROUP_ENCRYPTED` | Control arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrdo7mej available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `CmkBackingKeyRotationEnabled` | cmk-backing-key-rotation-enabled | `CMK_BACKING_KEY_ROTATION_ENABLED` | Control arn:aws:controlcatalog:::control/7305ygy72ra2amwqjl1bqrmrw available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `DmsReplicationNotPublic` | dms-replication-not-public | `DMS_REPLICATION_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dekrrxbiux86m6jdowdsbamze available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbTableEncryptedKms` | dynamodb-table-encrypted-kms | `DYNAMODB_TABLE_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/a0ufrfbomg90qbskltuop262u available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `EbsSnapshotPublicRestorableCheck` | ebs-snapshot-public-restorable-check | `EBS_SNAPSHOT_PUBLIC_RESTORABLE_CHECK` | Control arn:aws:controlcatalog:::control/87qo8rsoettjrxjevmjqcw1tu available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2EbsEncryptionByDefault` | ec2-ebs-encryption-by-default | `EC2_EBS_ENCRYPTION_BY_DEFAULT` | Control arn:aws:controlcatalog:::control/do2podvuuqioqdro24fny7tbf available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `EcrPrivateImageScanningEnabled` | ecr-private-image-scanning-enabled | `ECR_PRIVATE_IMAGE_SCANNING_ENABLED` | Control arn:aws:controlcatalog:::control/epy9khfb45x57ip53icl2uips available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `EcrPrivateTagImmutabilityEnabled` | ecr-private-tag-immutability-enabled | `ECR_PRIVATE_TAG_IMMUTABILITY_ENABLED` | Control arn:aws:controlcatalog:::control/8pq403aptcmfop6zz8apva0ev available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `EcsContainersReadonlyAccess` | ecs-containers-readonly-access | `ECS_CONTAINERS_READONLY_ACCESS` | Control arn:aws:controlcatalog:::control/o97ps7jz77phulwdjbgous4m available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `EfsEncryptedCheck` | efs-encrypted-check | `EFS_ENCRYPTED_CHECK` | Control arn:aws:controlcatalog:::control/8qmzz7l2841u6bvwpkiug38ta available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchEncryptedAtRest` | elasticsearch-encrypted-at-rest | `ELASTICSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/1htmm2mdbikdwrhu5bv79cmlr available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchNodeToNodeEncryptionCheck` | elasticsearch-node-to-node-encryption-check | `ELASTICSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/e6hqqjlnxgc60q5iectnqc3r9 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElbAcmCertificateRequired` | elb-acm-certificate-required | `ELB_ACM_CERTIFICATE_REQUIRED` | Control arn:aws:controlcatalog:::control/1e98pqwnhavm1drjqn1sc8mnr available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElbTlsHttpsListenersOnly` | elb-tls-https-listeners-only | `ELB_TLS_HTTPS_LISTENERS_ONLY` | Control arn:aws:controlcatalog:::control/7laz29268m0wkplaj7z2fxxl available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `EmrKerberosEnabled` | emr-kerberos-enabled | `EMR_KERBEROS_ENABLED` | Control arn:aws:controlcatalog:::control/4cunuftsudepk2g3243rpctmc available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `EncryptedVolumes` | encrypted-volumes | `ENCRYPTED_VOLUMES` | Control arn:aws:controlcatalog:::control/503uicglhjkokaajywfpt6ros available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamGroupHasUsersCheck` | iam-group-has-users-check | `IAM_GROUP_HAS_USERS_CHECK` | Control arn:aws:controlcatalog:::control/3jw8po9x95lr2nob65iaqhqir available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithAdminAccess` | iam-policy-no-statements-with-admin-access | `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` | Control arn:aws:controlcatalog:::control/byrg7iwyl4azhecyhqtq8ocw1 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserGroupMembershipCheck` | iam-user-group-membership-check | `IAM_USER_GROUP_MEMBERSHIP_CHECK` | Control arn:aws:controlcatalog:::control/36e8sbe5pvii5djj6ladnb4kj available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserNoPoliciesCheck` | iam-user-no-policies-check | `IAM_USER_NO_POLICIES_CHECK` | Control arn:aws:controlcatalog:::control/edlyctp7fji2loww5ndk0ym5w available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `KinesisStreamEncrypted` | kinesis-stream-encrypted | `KINESIS_STREAM_ENCRYPTED` | Control arn:aws:controlcatalog:::control/6u0kww8esj0lcjf72i3duupeu available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `KmsCmkNotScheduledForDeletion` | kms-cmk-not-scheduled-for-deletion | `KMS_CMK_NOT_SCHEDULED_FOR_DELETION` | Control arn:aws:controlcatalog:::control/4kbh6euysu0ufxhdzh76kq6rd available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaFunctionPublicAccessProhibited` | lambda-function-public-access-prohibited | `LAMBDA_FUNCTION_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/b2gzofz99eb7nsuj5g8wcimse available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchAccessControlEnabled` | opensearch-access-control-enabled | `OPENSEARCH_ACCESS_CONTROL_ENABLED` | Control arn:aws:controlcatalog:::control/ddbp3n81g63sq1c709vrl3zpu available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchAuditLoggingEnabled` | opensearch-audit-logging-enabled | `OPENSEARCH_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3elcownqqfvlxp08rlz4r8fj available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchEncryptedAtRest` | opensearch-encrypted-at-rest | `OPENSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/70u9gks728rcr33237rckvzbo available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchHttpsRequired` | opensearch-https-required | `OPENSEARCH_HTTPS_REQUIRED` | Control arn:aws:controlcatalog:::control/b11dsp1kbt9r0e3wbju3sayip available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchInVpcOnly` | opensearch-in-vpc-only | `OPENSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/eii6ethb01dgch5ruy0ycag5g available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchLogsToCloudwatch` | opensearch-logs-to-cloudwatch | `OPENSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/busl8v9ammpova2fu55ho38xr available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchNodeToNodeEncryptionCheck` | opensearch-node-to-node-encryption-check | `OPENSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/6zhndmw4dunmhrc0kgb7hbs4q available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsClusterDefaultAdminCheck` | rds-cluster-default-admin-check | `RDS_CLUSTER_DEFAULT_ADMIN_CHECK` | Control arn:aws:controlcatalog:::control/3szca4jqf4d69gib2s07ojqws available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstanceDefaultAdminCheck` | rds-instance-default-admin-check | `RDS_INSTANCE_DEFAULT_ADMIN_CHECK` | Control arn:aws:controlcatalog:::control/3e0wb9bthj32v3fnfcieo0j8i available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstancePublicAccessCheck` | rds-instance-public-access-check | `RDS_INSTANCE_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/4jc77cq1lcr7g64xywwypykv8 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotEncrypted` | rds-snapshot-encrypted | `RDS_SNAPSHOT_ENCRYPTED` | Control arn:aws:controlcatalog:::control/84hd48gyrb6e5ribkmsoub44c available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotsPublicProhibited` | rds-snapshots-public-prohibited | `RDS_SNAPSHOTS_PUBLIC_PROHIBITED` | Control arn:aws:controlcatalog:::control/1h4eyqyyonp19dlrreqf1i3w0 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsStorageEncrypted` | rds-storage-encrypted | `RDS_STORAGE_ENCRYPTED` | Control arn:aws:controlcatalog:::control/e34kieahgkm0lggs5g0s412jt available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftAuditLoggingEnabled` | redshift-audit-logging-enabled | `REDSHIFT_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/adj33e6m5rftzqprcwpkyp5op available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftClusterPublicAccessCheck` | redshift-cluster-public-access-check | `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/1oxkwnc4hwhi2ndv6ekwy7np7 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftDefaultAdminCheck` | redshift-default-admin-check | `REDSHIFT_DEFAULT_ADMIN_CHECK` | Control arn:aws:controlcatalog:::control/5rf6beapartikx8olup4sk4po available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftRequireTlsSsl` | redshift-require-tls-ssl | `REDSHIFT_REQUIRE_TLS_SSL` | Control arn:aws:controlcatalog:::control/dfbp3c8jerraflh2g68427p4k available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3AccountLevelPublicAccessBlocksPeriodic` | s3-account-level-public-access-blocks-periodic | `S3_ACCOUNT_LEVEL_PUBLIC_ACCESS_BLOCKS_PERIODIC` | Control arn:aws:controlcatalog:::control/6wmutsohbkwhfw6sf7cbt5e81 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketAclProhibited` | s3-bucket-acl-prohibited | `S3_BUCKET_ACL_PROHIBITED` | Control arn:aws:controlcatalog:::control/b8a1se57djwbr7y1vmk45gs4e available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPolicyGranteeCheck` | s3-bucket-policy-grantee-check | `S3_BUCKET_POLICY_GRANTEE_CHECK` | Control arn:aws:controlcatalog:::control/6cxj9kl0x1rhagbipexjockey available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicReadProhibited` | s3-bucket-public-read-prohibited | `S3_BUCKET_PUBLIC_READ_PROHIBITED` | Control arn:aws:controlcatalog:::control/8sw3pbid15t9cbww8d2w2qwgf available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicWriteProhibited` | s3-bucket-public-write-prohibited | `S3_BUCKET_PUBLIC_WRITE_PROHIBITED` | Control arn:aws:controlcatalog:::control/9j9nwxj789d82sypnukhyyowy available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketServerSideEncryptionEnabled` | s3-bucket-server-side-encryption-enabled | `S3_BUCKET_SERVER_SIDE_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/d4wgeffz6izrb627c2yb8nq8d available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketSslRequestsOnly` | s3-bucket-ssl-requests-only | `S3_BUCKET_SSL_REQUESTS_ONLY` | Control arn:aws:controlcatalog:::control/e5efjudq0b347dgxn86o8fg2o available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3DefaultEncryptionKms` | s3-default-encryption-kms | `S3_DEFAULT_ENCRYPTION_KMS` | Control arn:aws:controlcatalog:::control/733aqnvt31s52f1avti1exmx2 available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3EventNotificationsEnabled` | s3-event-notifications-enabled | `S3_EVENT_NOTIFICATIONS_ENABLED` | Control arn:aws:controlcatalog:::control/82tqvwxcg44szxjv4848ix8mx available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3LifecyclePolicyCheck` | s3-lifecycle-policy-check | `S3_LIFECYCLE_POLICY_CHECK` | Control arn:aws:controlcatalog:::control/ecvl63cyjjipix4cl2cqou63d available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerEndpointConfigurationKmsKeyConfigured` | sagemaker-endpoint-configuration-kms-key-configured | `SAGEMAKER_ENDPOINT_CONFIGURATION_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/i4cdcl01auws2k0z9x9nt0ka available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookInstanceKmsKeyConfigured` | sagemaker-notebook-instance-kms-key-configured | `SAGEMAKER_NOTEBOOK_INSTANCE_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/3b7ib9mi87kcw90atgx2nboax available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookNoDirectInternetAccess` | sagemaker-notebook-no-direct-internet-access | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS` | Control arn:aws:controlcatalog:::control/66gfl06uj1v999z53szvu0exa available in us-west-2 per ctrlcat snapshot 2026-12-29. |
| `SnsEncryptedKms` | sns-encrypted-kms | `SNS_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/bn8ygh3zsy33drdeojmu09a4z available in us-west-2 per ctrlcat snapshot 2026-12-29. |
