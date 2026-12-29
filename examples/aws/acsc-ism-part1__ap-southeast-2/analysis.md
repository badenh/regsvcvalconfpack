# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T05:29:32+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-ACSC-ISM-Part1.yaml`
- **input_sha256**: `a995e3300f6b7e7c0fc431074ee9de0fb1588360dd3cdc0236398c390c902107`
- **target_region**: `ap-southeast-2`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-ACSC-ISM-Part1.yaml', 'target': 'ap-southeast-2', 'analysis': 'out/acsc-ism-part1__ap-southeast-2.md', 'analysis_format': 'both', 'output': 'out/acsc-ism-part1__ap-southeast-2.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 107 |
| BLOCKED | 0 |
| LIKELY_DEPLOYABLE | 5 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 5 |
| CUSTOM | 0 |
| TOTAL | 117 |

## UNKNOWN (5)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `ElbPredefinedSecurityPolicySslCheck` | elb-predefined-security-policy-ssl-check | `ELB_PREDEFINED_SECURITY_POLICY_SSL_CHECK` | SourceIdentifier 'ELB_PREDEFINED_SECURITY_POLICY_SSL_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `ResponsePlanExistsMaintained` | response-plan-exists-maintained | `AWS_CONFIG_PROCESS_CHECK` | SourceIdentifier 'AWS_CONFIG_PROCESS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `SecurityAwarenessProgramExists` | security-awareness-program-exists | `AWS_CONFIG_PROCESS_CHECK` | SourceIdentifier 'AWS_CONFIG_PROCESS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `AuditLogPolicyExists` | audit-log-policy-exists | `AWS_CONFIG_PROCESS_CHECK` | SourceIdentifier 'AWS_CONFIG_PROCESS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (5)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `CodebuildProjectArtifactEncryption` | codebuild-project-artifact-encryption | `CODEBUILD_PROJECT_ARTIFACT_ENCRYPTION` | SourceIdentifier 'CODEBUILD_PROJECT_ARTIFACT_ENCRYPTION' not in Control Catalog; service 'codebuild' inferred from scope has 18 catalog controls available in ap-southeast-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `IamCustomerPolicyBlockedKmsActions` | iam-customer-policy-blocked-kms-actions | `IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 44 catalog controls available in ap-southeast-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `IamInlinePolicyBlockedKmsActions` | iam-inline-policy-blocked-kms-actions | `IAM_INLINE_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_INLINE_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 44 catalog controls available in ap-southeast-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterConfigurationCheck` | redshift-cluster-configuration-check | `REDSHIFT_CLUSTER_CONFIGURATION_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_CONFIGURATION_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 37 catalog controls available in ap-southeast-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterMaintenancesettingsCheck` | redshift-cluster-maintenancesettings-check | `REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 37 catalog controls available in ap-southeast-2 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (107)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AcmCertificateExpirationCheck` | acm-certificate-expiration-check | `ACM_CERTIFICATE_EXPIRATION_CHECK` | Control arn:aws:controlcatalog:::control/a6kwsgw65ayxiqg7dhzbz2n7w available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpToHttpsRedirectionCheck` | alb-http-to-https-redirection-check | `ALB_HTTP_TO_HTTPS_REDIRECTION_CHECK` | Control arn:aws:controlcatalog:::control/al4qqb9eufjozqgn8bbxxwg1p available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `AlbWafEnabled` | alb-waf-enabled | `ALB_WAF_ENABLED` | Control arn:aws:controlcatalog:::control/cbjkljv39xm9pnuitpntsm4xd available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwAssociatedWithWaf` | api-gw-associated-with-waf | `API_GW_ASSOCIATED_WITH_WAF` | Control arn:aws:controlcatalog:::control/6v5h4r1o0qmazty6uy4v641rg available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwCacheEnabledAndEncrypted` | api-gw-cache-enabled-and-encrypted | `API_GW_CACHE_ENABLED_AND_ENCRYPTED` | Control arn:aws:controlcatalog:::control/8yfgv1as4flg600mdijhjyq69 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwExecutionLoggingEnabled` | api-gw-execution-logging-enabled | `API_GW_EXECUTION_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/aayte0p9vah5rp97z6yfbytl2 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwSslEnabled` | api-gw-ssl-enabled | `API_GW_SSL_ENABLED` | Control arn:aws:controlcatalog:::control/elhhqhejew66ubuqpf8ankj1n available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `AuroraResourcesProtectedByBackupPlan` | aurora-resources-protected-by-backup-plan | `AURORA_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/5v9l25gsxucfgiowfbp5ixh7y available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `BackupPlanMinFrequencyAndMinRetentionCheck` | backup-plan-min-frequency-and-min-retention-check | `BACKUP_PLAN_MIN_FREQUENCY_AND_MIN_RETENTION_CHECK` | Control arn:aws:controlcatalog:::control/dagreqi0i3fitenunuuo4q64t available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `BackupPlanMinFrequencyAndMinRetentionCheck2` | backup-plan-min-frequency-and-min-retention-check-2 | `BACKUP_PLAN_MIN_FREQUENCY_AND_MIN_RETENTION_CHECK` | Control arn:aws:controlcatalog:::control/dagreqi0i3fitenunuuo4q64t available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `BackupRecoveryPointEncrypted` | backup-recovery-point-encrypted | `BACKUP_RECOVERY_POINT_ENCRYPTED` | Control arn:aws:controlcatalog:::control/f2z4q47tqvr1h0ovoy5klwp7o available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `BackupRecoveryPointManualDeletionDisabled` | backup-recovery-point-manual-deletion-disabled | `BACKUP_RECOVERY_POINT_MANUAL_DELETION_DISABLED` | Control arn:aws:controlcatalog:::control/d1wltz1jx8c4aok5062g4kzz3 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `BackupRecoveryPointMinimumRetentionCheck` | backup-recovery-point-minimum-retention-check | `BACKUP_RECOVERY_POINT_MINIMUM_RETENTION_CHECK` | Control arn:aws:controlcatalog:::control/m7a5gbdf08wg2o0en010mkng available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailCloudWatchLogsEnabled` | cloud-trail-cloud-watch-logs-enabled | `CLOUD_TRAIL_CLOUD_WATCH_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/9vnj728czsv4m6pflfqt21bw2 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailEnabled` | cloudtrail-enabled | `CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/8sdhbqfe2fsmh3b1i2b24xaic available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailEncryptionEnabled` | cloud-trail-encryption-enabled | `CLOUD_TRAIL_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/b5uo2i5cg3b32u00h3fx6fbrt available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailS3DataeventsEnabled` | cloudtrail-s3-dataevents-enabled | `CLOUDTRAIL_S3_DATAEVENTS_ENABLED` | Control arn:aws:controlcatalog:::control/1m3wi9y66gi199vwyqmu4lm4l available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailSecurityTrailEnabled` | cloudtrail-security-trail-enabled | `CLOUDTRAIL_SECURITY_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/ci7muk3pch8c7mmdkdd80dwum available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CodebuildProjectEnvironmentPrivilegedCheck` | codebuild-project-environment-privileged-check | `CODEBUILD_PROJECT_ENVIRONMENT_PRIVILEGED_CHECK` | Control arn:aws:controlcatalog:::control/b2ld0ruiijt1kgj7t8eom6xxm available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CodebuildProjectLoggingEnabled` | codebuild-project-logging-enabled | `CODEBUILD_PROJECT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/7s8cuo8eq3xclllqww29aqqb8 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CodebuildProjectS3LogsEncrypted` | codebuild-project-s3-logs-encrypted | `CODEBUILD_PROJECT_S3_LOGS_ENCRYPTED` | Control arn:aws:controlcatalog:::control/648oowjtx4ky4vsoam2pgmtn0 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CwLoggroupRetentionPeriodCheck` | cw-loggroup-retention-period-check | `CW_LOGGROUP_RETENTION_PERIOD_CHECK` | Control arn:aws:controlcatalog:::control/br8f3rbgtez3tn85jjem3nom available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `DbInstanceBackupEnabled` | db-instance-backup-enabled | `DB_INSTANCE_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/898hwfqbuq680d6e3gpzwilht available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbAutoscalingEnabled` | dynamodb-autoscaling-enabled | `DYNAMODB_AUTOSCALING_ENABLED` | Control arn:aws:controlcatalog:::control/55i15zi1ernedla1x1ymgz3gb available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbInBackupPlan` | dynamodb-in-backup-plan | `DYNAMODB_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dm91qhaj7bjtyrovbq0szj49u available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbPitrEnabled` | dynamodb-pitr-enabled | `DYNAMODB_PITR_ENABLED` | Control arn:aws:controlcatalog:::control/84nv76hw5unav96w8dhvnx5pw available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbTableEncryptedKms` | dynamodb-table-encrypted-kms | `DYNAMODB_TABLE_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/a0ufrfbomg90qbskltuop262u available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EbsInBackupPlan` | ebs-in-backup-plan | `EBS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/129gcq7rggc9ej3wpxym6renr available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2EbsEncryptionByDefault` | ec2-ebs-encryption-by-default | `EC2_EBS_ENCRYPTION_BY_DEFAULT` | Control arn:aws:controlcatalog:::control/do2podvuuqioqdro24fny7tbf available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2Imdsv2Check` | ec2-imdsv2-check | `EC2_IMDSV2_CHECK` | Control arn:aws:controlcatalog:::control/3ki3k37g4wid1qy6ztmyk8t8e available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceManagedBySsm` | ec2-instance-managed-by-systems-manager | `EC2_INSTANCE_MANAGED_BY_SSM` | Control arn:aws:controlcatalog:::control/4umpryrg5l61yhv1ixcdou0ma available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceProfileAttached` | ec2-instance-profile-attached | `EC2_INSTANCE_PROFILE_ATTACHED` | Control arn:aws:controlcatalog:::control/f31dtpeonlx0amimdud6i2pmd available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstanceAssociationComplianceStatusCheck` | ec2-managedinstance-association-compliance-status-check | `EC2_MANAGEDINSTANCE_ASSOCIATION_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/23cehjs5sagfqbdqtwk6tf8xd available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstancePatchComplianceStatusCheck` | ec2-managedinstance-patch-compliance-status-check | `EC2_MANAGEDINSTANCE_PATCH_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/9x8bliurtv4otol02qs02pgrf available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2ResourcesProtectedByBackupPlan` | ec2-resources-protected-by-backup-plan | `EC2_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/aqh482zxh1libhd8e5pff5r1w available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EcsContainersNonprivileged` | ecs-containers-nonprivileged | `ECS_CONTAINERS_NONPRIVILEGED` | Control arn:aws:controlcatalog:::control/8oogda2bfzrsgtf39ud9afu78 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EcsContainersReadonlyAccess` | ecs-containers-readonly-access | `ECS_CONTAINERS_READONLY_ACCESS` | Control arn:aws:controlcatalog:::control/o97ps7jz77phulwdjbgous4m available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EcsFargateLatestPlatformVersion` | ecs-fargate-latest-platform-version | `ECS_FARGATE_LATEST_PLATFORM_VERSION` | Control arn:aws:controlcatalog:::control/b5gsa6dy8lvvscbo6t7qwx3et available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EcsTaskDefinitionNonrootUser` | ecs-task-definition-nonroot-user | `ECS_TASK_DEFINITION_NONROOT_USER` | Control arn:aws:controlcatalog:::control/b1g22d0xhjkzfe0sic93z2or7 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EcsTaskDefinitionUserForHostModeCheck` | ecs-task-definition-user-for-host-mode-check | `ECS_TASK_DEFINITION_USER_FOR_HOST_MODE_CHECK` | Control arn:aws:controlcatalog:::control/1u5o8koaeizetwh45ww61jvkc available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EfsAccessPointEnforceUserIdentity` | efs-access-point-enforce-user-identity | `EFS_ACCESS_POINT_ENFORCE_USER_IDENTITY` | Control arn:aws:controlcatalog:::control/ah3x6zmzlhwmxsliu037dw9pu available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EfsEncryptedCheck` | efs-encrypted-check | `EFS_ENCRYPTED_CHECK` | Control arn:aws:controlcatalog:::control/8qmzz7l2841u6bvwpkiug38ta available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EfsInBackupPlan` | efs-in-backup-plan | `EFS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/d7tno6cknpf28fwxv732m7kou available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticBeanstalkManagedUpdatesEnabled` | elastic-beanstalk-managed-updates-enabled | `ELASTIC_BEANSTALK_MANAGED_UPDATES_ENABLED` | Control arn:aws:controlcatalog:::control/c6t4ikrmm22akjz243rjar3zf available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticacheRedisClusterAutomaticBackupCheck` | elasticache-redis-cluster-automatic-backup-check | `ELASTICACHE_REDIS_CLUSTER_AUTOMATIC_BACKUP_CHECK` | Control arn:aws:controlcatalog:::control/b49lm4qbixknybu7iouqvk06e available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchEncryptedAtRest` | elasticsearch-encrypted-at-rest | `ELASTICSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/1htmm2mdbikdwrhu5bv79cmlr available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchLogsToCloudwatch` | elasticsearch-logs-to-cloudwatch | `ELASTICSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/c2ziaexqoadwgu1ag4fy3jiub available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchNodeToNodeEncryptionCheck` | elasticsearch-node-to-node-encryption-check | `ELASTICSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/e6hqqjlnxgc60q5iectnqc3r9 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElbAcmCertificateRequired` | elb-acm-certificate-required | `ELB_ACM_CERTIFICATE_REQUIRED` | Control arn:aws:controlcatalog:::control/1e98pqwnhavm1drjqn1sc8mnr available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElbCrossZoneLoadBalancingEnabled` | elb-cross-zone-load-balancing-enabled | `ELB_CROSS_ZONE_LOAD_BALANCING_ENABLED` | Control arn:aws:controlcatalog:::control/5lxgd9myiavljcmdrcwpzssou available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElbLoggingEnabled` | elb-logging-enabled | `ELB_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/8abhdcvu10syqrdyfgr2300px available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElbTlsHttpsListenersOnly` | elb-tls-https-listeners-only | `ELB_TLS_HTTPS_LISTENERS_ONLY` | Control arn:aws:controlcatalog:::control/7laz29268m0wkplaj7z2fxxl available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Elbv2AcmCertificateRequired` | elbv2-acm-certificate-required | `ELBV2_ACM_CERTIFICATE_REQUIRED` | Control arn:aws:controlcatalog:::control/aazzef7lptl5umta6690p6u5c available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EncryptedVolumes` | encrypted-volumes | `ENCRYPTED_VOLUMES` | Control arn:aws:controlcatalog:::control/503uicglhjkokaajywfpt6ros available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `FsxResourcesProtectedByBackupPlan` | fsx-resources-protected-by-backup-plan | `FSX_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dc149jeebb30fim1ggic29kgq available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyEnabledCentralized` | guardduty-enabled-centralized | `GUARDDUTY_ENABLED_CENTRALIZED` | Control arn:aws:controlcatalog:::control/9xv17a25orapqa36e19o5b8lp available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamGroupHasUsersCheck` | iam-group-has-users-check | `IAM_GROUP_HAS_USERS_CHECK` | Control arn:aws:controlcatalog:::control/3jw8po9x95lr2nob65iaqhqir available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamNoInlinePolicyCheck` | iam-no-inline-policy-check | `IAM_NO_INLINE_POLICY_CHECK` | Control arn:aws:controlcatalog:::control/bi738zni6ovf9d6dagobqtk6g available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamPasswordPolicy` | iam-password-policy | `IAM_PASSWORD_POLICY` | Control arn:aws:controlcatalog:::control/dmb52g7tw004w9iede1pgb1fj available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithAdminAccess` | iam-policy-no-statements-with-admin-access | `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` | Control arn:aws:controlcatalog:::control/byrg7iwyl4azhecyhqtq8ocw1 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithFullAccess` | iam-policy-no-statements-with-full-access | `IAM_POLICY_NO_STATEMENTS_WITH_FULL_ACCESS` | Control arn:aws:controlcatalog:::control/1y2qzm1bd1pnickalkqh0613s available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserGroupMembershipCheck` | iam-user-group-membership-check | `IAM_USER_GROUP_MEMBERSHIP_CHECK` | Control arn:aws:controlcatalog:::control/36e8sbe5pvii5djj6ladnb4kj available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserMfaEnabled` | iam-user-mfa-enabled | `IAM_USER_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/7z1uzm6s8qk7ym7m0sm56cq0u available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `KinesisStreamEncrypted` | kinesis-stream-encrypted | `KINESIS_STREAM_ENCRYPTED` | Control arn:aws:controlcatalog:::control/6u0kww8esj0lcjf72i3duupeu available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `MfaEnabledForIamConsoleAccess` | mfa-enabled-for-iam-console-access | `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS` | Control arn:aws:controlcatalog:::control/1fvktjhpo9wdpt3pjb2wsz7nt available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `MultiRegionCloudTrailEnabled` | multi-region-cloudtrail-enabled | `MULTI_REGION_CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/d5kdbugbadk3r481vtwnvoynv available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchAuditLoggingEnabled` | opensearch-audit-logging-enabled | `OPENSEARCH_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3elcownqqfvlxp08rlz4r8fj available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchEncryptedAtRest` | opensearch-encrypted-at-rest | `OPENSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/70u9gks728rcr33237rckvzbo available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchHttpsRequired` | opensearch-https-required | `OPENSEARCH_HTTPS_REQUIRED` | Control arn:aws:controlcatalog:::control/b11dsp1kbt9r0e3wbju3sayip available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchLogsToCloudwatch` | opensearch-logs-to-cloudwatch | `OPENSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/busl8v9ammpova2fu55ho38xr available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchNodeToNodeEncryptionCheck` | opensearch-node-to-node-encryption-check | `OPENSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/6zhndmw4dunmhrc0kgb7hbs4q available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsAutomaticMinorVersionUpgradeEnabled` | rds-automatic-minor-version-upgrade-enabled | `RDS_AUTOMATIC_MINOR_VERSION_UPGRADE_ENABLED` | Control arn:aws:controlcatalog:::control/6ws6s5qbu95djrng4qa5kvdtx available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsClusterDeletionProtectionEnabled` | rds-cluster-deletion-protection-enabled | `RDS_CLUSTER_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/cza09cbbgj4p85o10budq0u30 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsClusterMultiAzEnabled` | rds-cluster-multi-az-enabled | `RDS_CLUSTER_MULTI_AZ_ENABLED` | Control arn:aws:controlcatalog:::control/4riakbawonwv6y4kfjj1y0lsq available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInBackupPlan` | rds-in-backup-plan | `RDS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/65zs7yhokrozr3ejpr072fj2r available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstanceDeletionProtectionEnabled` | rds-instance-deletion-protection-enabled | `RDS_INSTANCE_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/dvh6tu4zkh9fhkn7xzek0tr14 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstanceIamAuthenticationEnabled` | rds-instance-iam-authentication-enabled | `RDS_INSTANCE_IAM_AUTHENTICATION_ENABLED` | Control arn:aws:controlcatalog:::control/79pdo9ibh5vu7zjv87yymetc3 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstancePublicAccessCheck` | rds-instance-public-access-check | `RDS_INSTANCE_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/4jc77cq1lcr7g64xywwypykv8 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsLoggingEnabled` | rds-logging-enabled | `RDS_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3a7k1z5o943itc77t9ekmnykr available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsMultiAzSupport` | rds-multi-az-support | `RDS_MULTI_AZ_SUPPORT` | Control arn:aws:controlcatalog:::control/uoq8qmmfrrflt27ud1nb5cc7 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotEncrypted` | rds-snapshot-encrypted | `RDS_SNAPSHOT_ENCRYPTED` | Control arn:aws:controlcatalog:::control/84hd48gyrb6e5ribkmsoub44c available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsStorageEncrypted` | rds-storage-encrypted | `RDS_STORAGE_ENCRYPTED` | Control arn:aws:controlcatalog:::control/e34kieahgkm0lggs5g0s412jt available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftAuditLoggingEnabled` | redshift-audit-logging-enabled | `REDSHIFT_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/adj33e6m5rftzqprcwpkyp5op available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftBackupEnabled` | redshift-backup-enabled | `REDSHIFT_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/5raetjvvorzp8ch7z179frg7i available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftClusterKmsEnabled` | redshift-cluster-kms-enabled | `REDSHIFT_CLUSTER_KMS_ENABLED` | Control arn:aws:controlcatalog:::control/7a1sn8cow33mgz8w5pp5hoyqr available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftEnhancedVpcRoutingEnabled` | redshift-enhanced-vpc-routing-enabled | `REDSHIFT_ENHANCED_VPC_ROUTING_ENABLED` | Control arn:aws:controlcatalog:::control/b1xsz5qmfdvv321d2vbjoqhqo available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftRequireTlsSsl` | redshift-require-tls-ssl | `REDSHIFT_REQUIRE_TLS_SSL` | Control arn:aws:controlcatalog:::control/dfbp3c8jerraflh2g68427p4k available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RestrictedIncomingTraffic` | restricted-common-ports | `RESTRICTED_INCOMING_TRAFFIC` | Control arn:aws:controlcatalog:::control/df2ta5ytg2zatj1q7y5e09u32 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RootAccountHardwareMfaEnabled` | root-account-hardware-mfa-enabled | `ROOT_ACCOUNT_HARDWARE_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/227ph3vim64tdwv5mfagjd22r available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RootAccountMfaEnabled` | root-account-mfa-enabled | `ROOT_ACCOUNT_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/24izmu4k16gv9tvd7sexnyrfy available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketLoggingEnabled` | s3-bucket-logging-enabled | `S3_BUCKET_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/bd9d97ndoue5lss1zjjiecle4 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketReplicationEnabled` | s3-bucket-replication-enabled | `S3_BUCKET_REPLICATION_ENABLED` | Control arn:aws:controlcatalog:::control/1b5pd15ptedn8ojscxjla3dsc available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketServerSideEncryptionEnabled` | s3-bucket-server-side-encryption-enabled | `S3_BUCKET_SERVER_SIDE_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/d4wgeffz6izrb627c2yb8nq8d available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketSslRequestsOnly` | s3-bucket-ssl-requests-only | `S3_BUCKET_SSL_REQUESTS_ONLY` | Control arn:aws:controlcatalog:::control/e5efjudq0b347dgxn86o8fg2o available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketVersioningEnabled` | s3-bucket-versioning-enabled | `S3_BUCKET_VERSIONING_ENABLED` | Control arn:aws:controlcatalog:::control/e7pjiyz7qwijz4hvngvnsa61g available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3DefaultEncryptionKms` | s3-default-encryption-kms | `S3_DEFAULT_ENCRYPTION_KMS` | Control arn:aws:controlcatalog:::control/733aqnvt31s52f1avti1exmx2 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerEndpointConfigurationKmsKeyConfigured` | sagemaker-endpoint-configuration-kms-key-configured | `SAGEMAKER_ENDPOINT_CONFIGURATION_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/i4cdcl01auws2k0z9x9nt0ka available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookInstanceKmsKeyConfigured` | sagemaker-notebook-instance-kms-key-configured | `SAGEMAKER_NOTEBOOK_INSTANCE_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/3b7ib9mi87kcw90atgx2nboax available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `SecurityhubEnabled` | securityhub-enabled | `SECURITYHUB_ENABLED` | Control arn:aws:controlcatalog:::control/1klk5z4sby5l0cfx65dmq2dsk available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `SnsEncryptedKms` | sns-encrypted-kms | `SNS_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/bn8ygh3zsy33drdeojmu09a4z available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `VpcFlowLogsEnabled` | vpc-flow-logs-enabled | `VPC_FLOW_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/22484xhzccf9twis5gmdt7uic available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `VpcSgOpenOnlyToAuthorizedPorts` | vpc-sg-open-only-to-authorized-ports | `VPC_SG_OPEN_ONLY_TO_AUTHORIZED_PORTS` | Control arn:aws:controlcatalog:::control/csnvrw7mgr6rhsxaubf2tjvor available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalRuleNotEmpty` | waf-regional-rule-not-empty | `WAF_REGIONAL_RULE_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/7c7tc9pzwk0lwdy8uk8u3f2nw available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalRulegroupNotEmpty` | waf-regional-rulegroup-not-empty | `WAF_REGIONAL_RULEGROUP_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/33ix93zlvcyz8b6xjizbmak94 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalWebaclNotEmpty` | waf-regional-webacl-not-empty | `WAF_REGIONAL_WEBACL_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/88otqyypf6r0bj8g2tk4ysv5a available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Wafv2LoggingEnabled` | wafv2-logging-enabled | `WAFV2_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/e2295tj5r7h3b8s220ma33bxd available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
