# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T05:29:31+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-NZISM-Foundation.yaml`
- **input_sha256**: `af8ba0d3d670352ac69708f089b81770827a8af1a52d4cdeb92e31af9718b014`
- **target_region**: `ap-southeast-6`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-NZISM-Foundation.yaml', 'target': 'ap-southeast-6', 'analysis': 'out/nzism__ap-southeast-6.md', 'analysis_format': 'both', 'output': 'out/nzism__ap-southeast-6.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 40 |
| BLOCKED | 46 |
| LIKELY_DEPLOYABLE | 3 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 2 |
| CUSTOM | 0 |
| TOTAL | 91 |

## BLOCKED (46)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `ApiGwExecutionLoggingEnabled` | api-gw-execution-logging-enabled | `API_GW_EXECUTION_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/aayte0p9vah5rp97z6yfbytl2 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudfrontAccesslogsEnabled` | cloudfront-accesslogs-enabled | `CLOUDFRONT_ACCESSLOGS_ENABLED` | Control arn:aws:controlcatalog:::control/e7iqv7b0qx6hcpw912qqrmadf not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudfrontAssociatedWithWaf` | cloudfront-associated-with-waf | `CLOUDFRONT_ASSOCIATED_WITH_WAF` | Control arn:aws:controlcatalog:::control/19ho39b3x5e3nfw1wat1vmjqu not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudfrontDefaultRootObjectConfigured` | cloudfront-default-root-object-configured | `CLOUDFRONT_DEFAULT_ROOT_OBJECT_CONFIGURED` | Control arn:aws:controlcatalog:::control/jl8cyw64jfpl9cal11yzd2j7 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudfrontViewerPolicyHttps` | cloudfront-viewer-policy-https | `CLOUDFRONT_VIEWER_POLICY_HTTPS` | Control arn:aws:controlcatalog:::control/9g7y84m2v4q22ws0op5jqspup not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailS3DataeventsEnabled` | cloudtrail-s3-dataevents-enabled | `CLOUDTRAIL_S3_DATAEVENTS_ENABLED` | Control arn:aws:controlcatalog:::control/1m3wi9y66gi199vwyqmu4lm4l not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailSecurityTrailEnabled` | cloudtrail-security-trail-enabled | `CLOUDTRAIL_SECURITY_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/ci7muk3pch8c7mmdkdd80dwum not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudwatchLogGroupEncrypted` | cloudwatch-log-group-encrypted | `CLOUDWATCH_LOG_GROUP_ENCRYPTED` | Control arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrdo7mej not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `DmsReplicationNotPublic` | dms-replication-not-public | `DMS_REPLICATION_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dekrrxbiux86m6jdowdsbamze not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `DynamodbTableEncryptedKms` | dynamodb-table-encrypted-kms | `DYNAMODB_TABLE_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/a0ufrfbomg90qbskltuop262u not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceManagedBySystemsManager` | ec2-instance-managed-by-systems-manager | `EC2_INSTANCE_MANAGED_BY_SSM` | Control arn:aws:controlcatalog:::control/4umpryrg5l61yhv1ixcdou0ma not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstanceAssociationComplianceStatusCheck` | ec2-managedinstance-association-compliance-status-check | `EC2_MANAGEDINSTANCE_ASSOCIATION_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/23cehjs5sagfqbdqtwk6tf8xd not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstancePatchComplianceStatusCheck` | ec2-managedinstance-patch-compliance-status-check | `EC2_MANAGEDINSTANCE_PATCH_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/9x8bliurtv4otol02qs02pgrf not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EcrPrivateImageScanningEnabled` | ecr-private-image-scanning-enabled | `ECR_PRIVATE_IMAGE_SCANNING_ENABLED` | Control arn:aws:controlcatalog:::control/epy9khfb45x57ip53icl2uips not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EcsContainersNonprivileged` | ecs-containers-nonprivileged | `ECS_CONTAINERS_NONPRIVILEGED` | Control arn:aws:controlcatalog:::control/8oogda2bfzrsgtf39ud9afu78 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EcsContainersReadonlyAccess` | ecs-containers-readonly-access | `ECS_CONTAINERS_READONLY_ACCESS` | Control arn:aws:controlcatalog:::control/o97ps7jz77phulwdjbgous4m not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EfsEncryptedCheck` | efs-encrypted-check | `EFS_ENCRYPTED_CHECK` | Control arn:aws:controlcatalog:::control/8qmzz7l2841u6bvwpkiug38ta not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ElasticacheRedisClusterAutomaticBackupCheck` | elasticache-redis-cluster-automatic-backup-check | `ELASTICACHE_REDIS_CLUSTER_AUTOMATIC_BACKUP_CHECK` | Control arn:aws:controlcatalog:::control/b49lm4qbixknybu7iouqvk06e not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchEncryptedAtRest` | elasticsearch-encrypted-at-rest | `ELASTICSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/1htmm2mdbikdwrhu5bv79cmlr not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchInVpcOnly` | elasticsearch-in-vpc-only | `ELASTICSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/2civrte1w8tqff4vbtzdl4abq not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchNodeToNodeEncryptionCheck` | elasticsearch-node-to-node-encryption-check | `ELASTICSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/e6hqqjlnxgc60q5iectnqc3r9 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ElbTlsHttpsListenersOnly` | elb-tls-https-listeners-only | `ELB_TLS_HTTPS_LISTENERS_ONLY` | Control arn:aws:controlcatalog:::control/7laz29268m0wkplaj7z2fxxl not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EmrMasterNoPublicIp` | emr-master-no-public-ip | `EMR_MASTER_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/5cnql6so7p7bs0khdjodjr9e2 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyEksProtectionAuditEnabled` | guardduty-eks-protection-audit-enabled | `GUARDDUTY_EKS_PROTECTION_AUDIT_ENABLED` | Control arn:aws:controlcatalog:::control/5a655lmpvd9unwbmprdnsfqfp not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyEksProtectionRuntimeEnabled` | guardduty-eks-protection-runtime-enabled | `GUARDDUTY_EKS_PROTECTION_RUNTIME_ENABLED` | Control arn:aws:controlcatalog:::control/dikzbuvu6sbi9yxaz4afl3eau not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyEnabledCentralized` | guardduty-enabled-centralized | `GUARDDUTY_ENABLED_CENTRALIZED` | Control arn:aws:controlcatalog:::control/9xv17a25orapqa36e19o5b8lp not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyLambdaProtectionEnabled` | guardduty-lambda-protection-enabled | `GUARDDUTY_LAMBDA_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/cddslu04kkigkbldaw5gw91pz not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyRuntimeMonitoringEnabled` | guardduty-runtime-monitoring-enabled | `GUARDDUTY_RUNTIME_MONITORING_ENABLED` | Control arn:aws:controlcatalog:::control/609knjtfazpe87h2uwbsbyuhi not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyS3ProtectionEnabled` | guardduty-s3-protection-enabled | `GUARDDUTY_S3_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/dz2tkhtmiut2zjb1cs5iaityb not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `IamPasswordPolicy` | iam-password-policy | `IAM_PASSWORD_POLICY` | Control arn:aws:controlcatalog:::control/dmb52g7tw004w9iede1pgb1fj not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithAdminAccess` | iam-policy-no-statements-with-admin-access | `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` | Control arn:aws:controlcatalog:::control/byrg7iwyl4azhecyhqtq8ocw1 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `IamUserMfaEnabled` | iam-user-mfa-enabled | `IAM_USER_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/7z1uzm6s8qk7ym7m0sm56cq0u not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `MfaEnabledForIamConsoleAccess` | mfa-enabled-for-iam-console-access | `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS` | Control arn:aws:controlcatalog:::control/1fvktjhpo9wdpt3pjb2wsz7nt not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `OpensearchEncryptedAtRest` | opensearch-encrypted-at-rest | `OPENSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/70u9gks728rcr33237rckvzbo not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `OpensearchInVpcOnly` | opensearch-in-vpc-only | `OPENSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/eii6ethb01dgch5ruy0ycag5g not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `OpensearchNodeToNodeEncryptionCheck` | opensearch-node-to-node-encryption-check | `OPENSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/6zhndmw4dunmhrc0kgb7hbs4q not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RedshiftBackupEnabled` | redshift-backup-enabled | `REDSHIFT_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/5raetjvvorzp8ch7z179frg7i not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RootAccountHardwareMfaEnabled` | root-account-hardware-mfa-enabled | `ROOT_ACCOUNT_HARDWARE_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/227ph3vim64tdwv5mfagjd22r not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RootAccountMfaEnabled` | root-account-mfa-enabled | `ROOT_ACCOUNT_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/24izmu4k16gv9tvd7sexnyrfy not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `SagemakerEndpointConfigurationKmsKeyConfigured` | sagemaker-endpoint-configuration-kms-key-configured | `SAGEMAKER_ENDPOINT_CONFIGURATION_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/i4cdcl01auws2k0z9x9nt0ka not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookInstanceKmsKeyConfigured` | sagemaker-notebook-instance-kms-key-configured | `SAGEMAKER_NOTEBOOK_INSTANCE_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/3b7ib9mi87kcw90atgx2nboax not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookNoDirectInternetAccess` | sagemaker-notebook-no-direct-internet-access | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS` | Control arn:aws:controlcatalog:::control/66gfl06uj1v999z53szvu0exa not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `SecretsmanagerUsingCmk` | secretsmanager-using-cmk | `SECRETSMANAGER_USING_CMK` | Control arn:aws:controlcatalog:::control/cvyb00yl82opa9octif63s9b1 not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `SecurityhubEnabled` | securityhub-enabled | `SECURITYHUB_ENABLED` | Control arn:aws:controlcatalog:::control/1klk5z4sby5l0cfx65dmq2dsk not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `Wafv2LoggingEnabled` | wafv2-logging-enabled | `WAFV2_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/e2295tj5r7h3b8s220ma33bxd not available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |

## UNKNOWN (2)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `ElbCustomSecurityPolicySslCheck` | elb-custom-security-policy-ssl-check | `ELB_CUSTOM_SECURITY_POLICY_SSL_CHECK` | SourceIdentifier 'ELB_CUSTOM_SECURITY_POLICY_SSL_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (3)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `Ec2InstancesInVpc` | ec2-instances-in-vpc | `INSTANCES_IN_VPC` | SourceIdentifier 'INSTANCES_IN_VPC' not in Control Catalog; service 'ec2' inferred from scope has 73 catalog controls available in ap-southeast-6 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterConfigurationCheck` | redshift-cluster-configuration-check | `REDSHIFT_CLUSTER_CONFIGURATION_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_CONFIGURATION_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 15 catalog controls available in ap-southeast-6 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterMaintenancesettingsCheck` | redshift-cluster-maintenancesettings-check | `REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 15 catalog controls available in ap-southeast-6 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (40)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AcmCertificateExpirationCheck` | acm-certificate-expiration-check | `ACM_CERTIFICATE_EXPIRATION_CHECK` | Control arn:aws:controlcatalog:::control/a6kwsgw65ayxiqg7dhzbz2n7w available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpToHttpsRedirectionCheck` | alb-http-to-https-redirection-check | `ALB_HTTP_TO_HTTPS_REDIRECTION_CHECK` | Control arn:aws:controlcatalog:::control/al4qqb9eufjozqgn8bbxxwg1p available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailCloudWatchLogsEnabled` | cloud-trail-cloud-watch-logs-enabled | `CLOUD_TRAIL_CLOUD_WATCH_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/9vnj728czsv4m6pflfqt21bw2 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailEncryptionEnabled` | cloud-trail-encryption-enabled | `CLOUD_TRAIL_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/b5uo2i5cg3b32u00h3fx6fbrt available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailLogFileValidationEnabled` | cloud-trail-log-file-validation-enabled | `CLOUD_TRAIL_LOG_FILE_VALIDATION_ENABLED` | Control arn:aws:controlcatalog:::control/85z4kpyxbo5nepzfwbfwwxjx7 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailEnabled` | cloudtrail-enabled | `CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/8sdhbqfe2fsmh3b1i2b24xaic available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CmkBackingKeyRotationEnabled` | cmk-backing-key-rotation-enabled | `CMK_BACKING_KEY_ROTATION_ENABLED` | Control arn:aws:controlcatalog:::control/7305ygy72ra2amwqjl1bqrmrw available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `CwLoggroupRetentionPeriodCheck` | cw-loggroup-retention-period-check | `CW_LOGGROUP_RETENTION_PERIOD_CHECK` | Control arn:aws:controlcatalog:::control/br8f3rbgtez3tn85jjem3nom available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `DbInstanceBackupEnabled` | db-instance-backup-enabled | `DB_INSTANCE_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/898hwfqbuq680d6e3gpzwilht available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `DynamodbAutoscalingEnabled` | dynamodb-autoscaling-enabled | `DYNAMODB_AUTOSCALING_ENABLED` | Control arn:aws:controlcatalog:::control/55i15zi1ernedla1x1ymgz3gb available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `DynamodbPitrEnabled` | dynamodb-pitr-enabled | `DYNAMODB_PITR_ENABLED` | Control arn:aws:controlcatalog:::control/84nv76hw5unav96w8dhvnx5pw available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EbsSnapshotPublicRestorableCheck` | ebs-snapshot-public-restorable-check | `EBS_SNAPSHOT_PUBLIC_RESTORABLE_CHECK` | Control arn:aws:controlcatalog:::control/87qo8rsoettjrxjevmjqcw1tu available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `Ec2EbsEncryptionByDefault` | ec2-ebs-encryption-by-default | `EC2_EBS_ENCRYPTION_BY_DEFAULT` | Control arn:aws:controlcatalog:::control/do2podvuuqioqdro24fny7tbf available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `Ec2Imdsv2Check` | ec2-imdsv2-check | `EC2_IMDSV2_CHECK` | Control arn:aws:controlcatalog:::control/3ki3k37g4wid1qy6ztmyk8t8e available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceNoPublicIp` | ec2-instance-no-public-ip | `EC2_INSTANCE_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/4v7xtm83uvvyulk1wwpm4qm3s available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ElasticBeanstalkManagedUpdatesEnabled` | elastic-beanstalk-managed-updates-enabled | `ELASTIC_BEANSTALK_MANAGED_UPDATES_ENABLED` | Control arn:aws:controlcatalog:::control/c6t4ikrmm22akjz243rjar3zf available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ElbCrossZoneLoadBalancingEnabled` | elb-cross-zone-load-balancing-enabled | `ELB_CROSS_ZONE_LOAD_BALANCING_ENABLED` | Control arn:aws:controlcatalog:::control/5lxgd9myiavljcmdrcwpzssou available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `ElbLoggingEnabled` | elb-logging-enabled | `ELB_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/8abhdcvu10syqrdyfgr2300px available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `EncryptedVolumes` | encrypted-volumes | `ENCRYPTED_VOLUMES` | Control arn:aws:controlcatalog:::control/503uicglhjkokaajywfpt6ros available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `LambdaFunctionPublicAccessProhibited` | lambda-function-public-access-prohibited | `LAMBDA_FUNCTION_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/b2gzofz99eb7nsuj5g8wcimse available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsAutomaticMinorVersionUpgradeEnabled` | rds-automatic-minor-version-upgrade-enabled | `RDS_AUTOMATIC_MINOR_VERSION_UPGRADE_ENABLED` | Control arn:aws:controlcatalog:::control/6ws6s5qbu95djrng4qa5kvdtx available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsClusterDeletionProtectionEnabled` | rds-cluster-deletion-protection-enabled | `RDS_CLUSTER_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/cza09cbbgj4p85o10budq0u30 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsInstanceDeletionProtectionEnabled` | rds-instance-deletion-protection-enabled | `RDS_INSTANCE_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/dvh6tu4zkh9fhkn7xzek0tr14 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsInstancePublicAccessCheck` | rds-instance-public-access-check | `RDS_INSTANCE_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/4jc77cq1lcr7g64xywwypykv8 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsLoggingEnabled` | rds-logging-enabled | `RDS_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3a7k1z5o943itc77t9ekmnykr available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotEncrypted` | rds-snapshot-encrypted | `RDS_SNAPSHOT_ENCRYPTED` | Control arn:aws:controlcatalog:::control/84hd48gyrb6e5ribkmsoub44c available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotsPublicProhibited` | rds-snapshots-public-prohibited | `RDS_SNAPSHOTS_PUBLIC_PROHIBITED` | Control arn:aws:controlcatalog:::control/1h4eyqyyonp19dlrreqf1i3w0 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RdsStorageEncrypted` | rds-storage-encrypted | `RDS_STORAGE_ENCRYPTED` | Control arn:aws:controlcatalog:::control/e34kieahgkm0lggs5g0s412jt available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RedshiftClusterPublicAccessCheck` | redshift-cluster-public-access-check | `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/1oxkwnc4hwhi2ndv6ekwy7np7 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RedshiftRequireTlsSsl` | redshift-require-tls-ssl | `REDSHIFT_REQUIRE_TLS_SSL` | Control arn:aws:controlcatalog:::control/dfbp3c8jerraflh2g68427p4k available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `RestrictedSsh` | restricted-ssh | `INCOMING_SSH_DISABLED` | Control arn:aws:controlcatalog:::control/6rilu41n0gb9w6mxrkyewoer4 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `S3AccountLevelPublicAccessBlocksPeriodic` | s3-account-level-public-access-blocks-periodic | `S3_ACCOUNT_LEVEL_PUBLIC_ACCESS_BLOCKS_PERIODIC` | Control arn:aws:controlcatalog:::control/6wmutsohbkwhfw6sf7cbt5e81 available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicReadProhibited` | s3-bucket-public-read-prohibited | `S3_BUCKET_PUBLIC_READ_PROHIBITED` | Control arn:aws:controlcatalog:::control/8sw3pbid15t9cbww8d2w2qwgf available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicWriteProhibited` | s3-bucket-public-write-prohibited | `S3_BUCKET_PUBLIC_WRITE_PROHIBITED` | Control arn:aws:controlcatalog:::control/9j9nwxj789d82sypnukhyyowy available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `S3BucketServerSideEncryptionEnabled` | s3-bucket-server-side-encryption-enabled | `S3_BUCKET_SERVER_SIDE_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/d4wgeffz6izrb627c2yb8nq8d available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `S3BucketSslRequestsOnly` | s3-bucket-ssl-requests-only | `S3_BUCKET_SSL_REQUESTS_ONLY` | Control arn:aws:controlcatalog:::control/e5efjudq0b347dgxn86o8fg2o available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `SsmDocumentNotPublic` | ssm-document-not-public | `SSM_DOCUMENT_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dfanrd8y5p7oj8fjyugqnakfr available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `VpcDefaultSecurityGroupClosed` | vpc-default-security-group-closed | `VPC_DEFAULT_SECURITY_GROUP_CLOSED` | Control arn:aws:controlcatalog:::control/3ucly6t3j33t5zhbzy45l619n available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `VpcFlowLogsEnabled` | vpc-flow-logs-enabled | `VPC_FLOW_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/22484xhzccf9twis5gmdt7uic available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
| `VpcSgOpenOnlyToAuthorizedPorts` | vpc-sg-open-only-to-authorized-ports | `VPC_SG_OPEN_ONLY_TO_AUTHORIZED_PORTS` | Control arn:aws:controlcatalog:::control/csnvrw7mgr6rhsxaubf2tjvor available in ap-southeast-6 per ctrlcat snapshot 2026-12-29. |
