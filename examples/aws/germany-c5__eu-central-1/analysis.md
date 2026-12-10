# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-09T23:03:16+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-Germany-C5.yaml`
- **input_sha256**: `f95bd9a8397353d5ecdbbcd4be6de1ec3e2a2d0b6368b7e57be52196076f7867`
- **target_region**: `eu-central-1`
- **ctrlcat_snapshot_date**: `2026-12-09`
- **ctrlcat_sealed_at**: `2026-12-09T20:22:41+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-09`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-Germany-C5.yaml', 'target': 'eu-central-1', 'analysis': 'out/germany-c5__eu-central-1.md', 'analysis_format': 'both', 'output': 'out/germany-c5__eu-central-1.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 120 |
| BLOCKED | 0 |
| LIKELY_DEPLOYABLE | 3 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 3 |
| CUSTOM | 0 |
| TOTAL | 126 |

## UNKNOWN (3)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AccessKeysRotated` | access-keys-rotated | `ACCESS_KEYS_ROTATED` | SourceIdentifier 'ACCESS_KEYS_ROTATED' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `ElbPredefinedSecurityPolicySslCheck` | elb-predefined-security-policy-ssl-check | `ELB_PREDEFINED_SECURITY_POLICY_SSL_CHECK` | SourceIdentifier 'ELB_PREDEFINED_SECURITY_POLICY_SSL_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (3)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `CodebuildProjectArtifactEncryption` | codebuild-project-artifact-encryption | `CODEBUILD_PROJECT_ARTIFACT_ENCRYPTION` | SourceIdentifier 'CODEBUILD_PROJECT_ARTIFACT_ENCRYPTION' not in Control Catalog; service 'codebuild' inferred from scope has 18 catalog controls available in eu-central-1 — service is reachable. Verify the specific managed rule availability with AWS. |
| `InstancesInVpc` | ec2-instances-in-vpc | `INSTANCES_IN_VPC` | SourceIdentifier 'INSTANCES_IN_VPC' not in Control Catalog; service 'ec2' inferred from scope has 156 catalog controls available in eu-central-1 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterConfigurationCheck` | redshift-cluster-configuration-check | `REDSHIFT_CLUSTER_CONFIGURATION_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_CONFIGURATION_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 37 catalog controls available in eu-central-1 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (120)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AlbHttpDropInvalidHeaderEnabled` | alb-http-drop-invalid-header-enabled | `ALB_HTTP_DROP_INVALID_HEADER_ENABLED` | Control arn:aws:controlcatalog:::control/3zmcr7k70jd9p67y5h1gksa26 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `AlbHttpToHttpsRedirectionCheck` | alb-http-to-https-redirection-check | `ALB_HTTP_TO_HTTPS_REDIRECTION_CHECK` | Control arn:aws:controlcatalog:::control/al4qqb9eufjozqgn8bbxxwg1p available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `AlbWafEnabled` | alb-waf-enabled | `ALB_WAF_ENABLED` | Control arn:aws:controlcatalog:::control/cbjkljv39xm9pnuitpntsm4xd available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ApiGwAssociatedWithWaf` | api-gw-associated-with-waf | `API_GW_ASSOCIATED_WITH_WAF` | Control arn:aws:controlcatalog:::control/6v5h4r1o0qmazty6uy4v641rg available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ApiGwCacheEnabledAndEncrypted` | api-gw-cache-enabled-and-encrypted | `API_GW_CACHE_ENABLED_AND_ENCRYPTED` | Control arn:aws:controlcatalog:::control/8yfgv1as4flg600mdijhjyq69 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ApiGwExecutionLoggingEnabled` | api-gw-execution-logging-enabled | `API_GW_EXECUTION_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/aayte0p9vah5rp97z6yfbytl2 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ApiGwSslEnabled` | api-gw-ssl-enabled | `API_GW_SSL_ENABLED` | Control arn:aws:controlcatalog:::control/elhhqhejew66ubuqpf8ankj1n available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `AuroraResourcesProtectedByBackupPlan` | aurora-resources-protected-by-backup-plan | `AURORA_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/5v9l25gsxucfgiowfbp5ixh7y available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `AutoscalingGroupElbHealthcheckRequired` | autoscaling-group-elb-healthcheck-required | `AUTOSCALING_GROUP_ELB_HEALTHCHECK_REQUIRED` | Control arn:aws:controlcatalog:::control/67ddhxlwnbbh3y9b1t63uhq7t available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `BackupPlanMinFrequencyAndMinRetentionCheck` | backup-plan-min-frequency-and-min-retention-check | `BACKUP_PLAN_MIN_FREQUENCY_AND_MIN_RETENTION_CHECK` | Control arn:aws:controlcatalog:::control/dagreqi0i3fitenunuuo4q64t available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `BackupRecoveryPointManualDeletionDisabled` | backup-recovery-point-manual-deletion-disabled | `BACKUP_RECOVERY_POINT_MANUAL_DELETION_DISABLED` | Control arn:aws:controlcatalog:::control/d1wltz1jx8c4aok5062g4kzz3 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `BackupRecoveryPointMinimumRetentionCheck` | backup-recovery-point-minimum-retention-check | `BACKUP_RECOVERY_POINT_MINIMUM_RETENTION_CHECK` | Control arn:aws:controlcatalog:::control/m7a5gbdf08wg2o0en010mkng available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `BeanstalkEnhancedHealthReportingEnabled` | beanstalk-enhanced-health-reporting-enabled | `BEANSTALK_ENHANCED_HEALTH_REPORTING_ENABLED` | Control arn:aws:controlcatalog:::control/dw4ny8jtkvna1j52wkfahm0c5 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ClbMultipleAz` | clb-multiple-az | `CLB_MULTIPLE_AZ` | Control arn:aws:controlcatalog:::control/dluqcbql2n5lgummqhdfjdntg available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CloudTrailCloudWatchLogsEnabled` | cloud-trail-cloud-watch-logs-enabled | `CLOUD_TRAIL_CLOUD_WATCH_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/9vnj728czsv4m6pflfqt21bw2 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CloudTrailEnabled` | cloudtrail-enabled | `CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/8sdhbqfe2fsmh3b1i2b24xaic available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CloudTrailEncryptionEnabled` | cloud-trail-encryption-enabled | `CLOUD_TRAIL_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/b5uo2i5cg3b32u00h3fx6fbrt available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CloudTrailLogFileValidationEnabled` | cloud-trail-log-file-validation-enabled | `CLOUD_TRAIL_LOG_FILE_VALIDATION_ENABLED` | Control arn:aws:controlcatalog:::control/85z4kpyxbo5nepzfwbfwwxjx7 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CloudtrailS3DataeventsEnabled` | cloudtrail-s3-dataevents-enabled | `CLOUDTRAIL_S3_DATAEVENTS_ENABLED` | Control arn:aws:controlcatalog:::control/1m3wi9y66gi199vwyqmu4lm4l available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CloudtrailSecurityTrailEnabled` | cloudtrail-security-trail-enabled | `CLOUDTRAIL_SECURITY_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/ci7muk3pch8c7mmdkdd80dwum available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CloudwatchLogGroupEncrypted` | cloudwatch-log-group-encrypted | `CLOUDWATCH_LOG_GROUP_ENCRYPTED` | Control arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrdo7mej available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CmkBackingKeyRotationEnabled` | cmk-backing-key-rotation-enabled | `CMK_BACKING_KEY_ROTATION_ENABLED` | Control arn:aws:controlcatalog:::control/7305ygy72ra2amwqjl1bqrmrw available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CodebuildProjectEnvvarAwscredCheck` | codebuild-project-envvar-awscred-check | `CODEBUILD_PROJECT_ENVVAR_AWSCRED_CHECK` | Control arn:aws:controlcatalog:::control/6kg4ss4gs28vs877f2sy01hf7 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CodebuildProjectLoggingEnabled` | codebuild-project-logging-enabled | `CODEBUILD_PROJECT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/7s8cuo8eq3xclllqww29aqqb8 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `CwLoggroupRetentionPeriodCheck` | cw-loggroup-retention-period-check | `CW_LOGGROUP_RETENTION_PERIOD_CHECK` | Control arn:aws:controlcatalog:::control/br8f3rbgtez3tn85jjem3nom available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `DbInstanceBackupEnabled` | db-instance-backup-enabled | `DB_INSTANCE_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/898hwfqbuq680d6e3gpzwilht available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `DmsReplicationNotPublic` | dms-replication-not-public | `DMS_REPLICATION_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dekrrxbiux86m6jdowdsbamze available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `DynamodbAutoscalingEnabled` | dynamodb-autoscaling-enabled | `DYNAMODB_AUTOSCALING_ENABLED` | Control arn:aws:controlcatalog:::control/55i15zi1ernedla1x1ymgz3gb available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `DynamodbInBackupPlan` | dynamodb-in-backup-plan | `DYNAMODB_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dm91qhaj7bjtyrovbq0szj49u available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `DynamodbPitrEnabled` | dynamodb-pitr-enabled | `DYNAMODB_PITR_ENABLED` | Control arn:aws:controlcatalog:::control/84nv76hw5unav96w8dhvnx5pw available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `DynamodbTableEncryptedKms` | dynamodb-table-encrypted-kms | `DYNAMODB_TABLE_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/a0ufrfbomg90qbskltuop262u available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `DynamodbThroughputLimitCheck` | dynamodb-throughput-limit-check | `DYNAMODB_THROUGHPUT_LIMIT_CHECK` | Control arn:aws:controlcatalog:::control/e962xnnuz3i5h3018afnpet2c available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EbsInBackupPlan` | ebs-in-backup-plan | `EBS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/129gcq7rggc9ej3wpxym6renr available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EbsSnapshotPublicRestorableCheck` | ebs-snapshot-public-restorable-check | `EBS_SNAPSHOT_PUBLIC_RESTORABLE_CHECK` | Control arn:aws:controlcatalog:::control/87qo8rsoettjrxjevmjqcw1tu available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `Ec2EbsEncryptionByDefault` | ec2-ebs-encryption-by-default | `EC2_EBS_ENCRYPTION_BY_DEFAULT` | Control arn:aws:controlcatalog:::control/do2podvuuqioqdro24fny7tbf available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `Ec2InstanceNoPublicIp` | ec2-instance-no-public-ip | `EC2_INSTANCE_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/4v7xtm83uvvyulk1wwpm4qm3s available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `Ec2ResourcesProtectedByBackupPlan` | ec2-resources-protected-by-backup-plan | `EC2_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/aqh482zxh1libhd8e5pff5r1w available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EcrPrivateImageScanningEnabled` | ecr-private-image-scanning-enabled | `ECR_PRIVATE_IMAGE_SCANNING_ENABLED` | Control arn:aws:controlcatalog:::control/epy9khfb45x57ip53icl2uips available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EcsContainersNonprivileged` | ecs-containers-nonprivileged | `ECS_CONTAINERS_NONPRIVILEGED` | Control arn:aws:controlcatalog:::control/8oogda2bfzrsgtf39ud9afu78 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EcsContainersReadonlyAccess` | ecs-containers-readonly-access | `ECS_CONTAINERS_READONLY_ACCESS` | Control arn:aws:controlcatalog:::control/o97ps7jz77phulwdjbgous4m available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EcsTaskDefinitionUserForHostModeCheck` | ecs-task-definition-user-for-host-mode-check | `ECS_TASK_DEFINITION_USER_FOR_HOST_MODE_CHECK` | Control arn:aws:controlcatalog:::control/1u5o8koaeizetwh45ww61jvkc available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EfsAccessPointEnforceRootDirectory` | efs-access-point-enforce-root-directory | `EFS_ACCESS_POINT_ENFORCE_ROOT_DIRECTORY` | Control arn:aws:controlcatalog:::control/110ut5q8qpnl7xpegp1h3l6he available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EfsAccessPointEnforceUserIdentity` | efs-access-point-enforce-user-identity | `EFS_ACCESS_POINT_ENFORCE_USER_IDENTITY` | Control arn:aws:controlcatalog:::control/ah3x6zmzlhwmxsliu037dw9pu available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EfsEncryptedCheck` | efs-encrypted-check | `EFS_ENCRYPTED_CHECK` | Control arn:aws:controlcatalog:::control/8qmzz7l2841u6bvwpkiug38ta available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EfsInBackupPlan` | efs-in-backup-plan | `EFS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/d7tno6cknpf28fwxv732m7kou available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ElasticacheRedisClusterAutomaticBackupCheck` | elasticache-redis-cluster-automatic-backup-check | `ELASTICACHE_REDIS_CLUSTER_AUTOMATIC_BACKUP_CHECK` | Control arn:aws:controlcatalog:::control/b49lm4qbixknybu7iouqvk06e available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ElasticsearchEncryptedAtRest` | elasticsearch-encrypted-at-rest | `ELASTICSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/1htmm2mdbikdwrhu5bv79cmlr available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ElasticsearchInVpcOnly` | elasticsearch-in-vpc-only | `ELASTICSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/2civrte1w8tqff4vbtzdl4abq available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ElasticsearchLogsToCloudwatch` | elasticsearch-logs-to-cloudwatch | `ELASTICSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/c2ziaexqoadwgu1ag4fy3jiub available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ElasticsearchNodeToNodeEncryptionCheck` | elasticsearch-node-to-node-encryption-check | `ELASTICSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/e6hqqjlnxgc60q5iectnqc3r9 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ElbCrossZoneLoadBalancingEnabled` | elb-cross-zone-load-balancing-enabled | `ELB_CROSS_ZONE_LOAD_BALANCING_ENABLED` | Control arn:aws:controlcatalog:::control/5lxgd9myiavljcmdrcwpzssou available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ElbLoggingEnabled` | elb-logging-enabled | `ELB_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/8abhdcvu10syqrdyfgr2300px available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `ElbTlsHttpsListenersOnly` | elb-tls-https-listeners-only | `ELB_TLS_HTTPS_LISTENERS_ONLY` | Control arn:aws:controlcatalog:::control/7laz29268m0wkplaj7z2fxxl available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `Elbv2MultipleAz` | elbv2-multiple-az | `ELBV2_MULTIPLE_AZ` | Control arn:aws:controlcatalog:::control/au753k848924ler17ha89todl available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EmrKerberosEnabled` | emr-kerberos-enabled | `EMR_KERBEROS_ENABLED` | Control arn:aws:controlcatalog:::control/4cunuftsudepk2g3243rpctmc available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EmrMasterNoPublicIp` | emr-master-no-public-ip | `EMR_MASTER_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/5cnql6so7p7bs0khdjodjr9e2 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `EncryptedVolumes` | encrypted-volumes | `ENCRYPTED_VOLUMES` | Control arn:aws:controlcatalog:::control/503uicglhjkokaajywfpt6ros available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `FsxResourcesProtectedByBackupPlan` | fsx-resources-protected-by-backup-plan | `FSX_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dc149jeebb30fim1ggic29kgq available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `GuarddutyEnabledCentralized` | guardduty-enabled-centralized | `GUARDDUTY_ENABLED_CENTRALIZED` | Control arn:aws:controlcatalog:::control/9xv17a25orapqa36e19o5b8lp available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `IamGroupHasUsersCheck` | iam-group-has-users-check | `IAM_GROUP_HAS_USERS_CHECK` | Control arn:aws:controlcatalog:::control/3jw8po9x95lr2nob65iaqhqir available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `IamPasswordPolicy` | iam-password-policy | `IAM_PASSWORD_POLICY` | Control arn:aws:controlcatalog:::control/dmb52g7tw004w9iede1pgb1fj available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `IamPolicyNoStatementsWithFullAccess` | iam-policy-no-statements-with-full-access | `IAM_POLICY_NO_STATEMENTS_WITH_FULL_ACCESS` | Control arn:aws:controlcatalog:::control/1y2qzm1bd1pnickalkqh0613s available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `IamUserGroupMembershipCheck` | iam-user-group-membership-check | `IAM_USER_GROUP_MEMBERSHIP_CHECK` | Control arn:aws:controlcatalog:::control/36e8sbe5pvii5djj6ladnb4kj available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `IamUserMfaEnabled` | iam-user-mfa-enabled | `IAM_USER_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/7z1uzm6s8qk7ym7m0sm56cq0u available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `IamUserNoPoliciesCheck` | iam-user-no-policies-check | `IAM_USER_NO_POLICIES_CHECK` | Control arn:aws:controlcatalog:::control/edlyctp7fji2loww5ndk0ym5w available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `IncomingSshDisabled` | restricted-ssh | `INCOMING_SSH_DISABLED` | Control arn:aws:controlcatalog:::control/6rilu41n0gb9w6mxrkyewoer4 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `InternetGatewayAuthorizedVpcOnly` | internet-gateway-authorized-vpc-only | `INTERNET_GATEWAY_AUTHORIZED_VPC_ONLY` | Control arn:aws:controlcatalog:::control/1d908j9c0qtyr5vq7mora1ht2 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `KinesisStreamEncrypted` | kinesis-stream-encrypted | `KINESIS_STREAM_ENCRYPTED` | Control arn:aws:controlcatalog:::control/6u0kww8esj0lcjf72i3duupeu available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `LambdaFunctionPublicAccessProhibited` | lambda-function-public-access-prohibited | `LAMBDA_FUNCTION_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/b2gzofz99eb7nsuj5g8wcimse available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `LambdaInsideVpc` | lambda-inside-vpc | `LAMBDA_INSIDE_VPC` | Control arn:aws:controlcatalog:::control/jy5yd51dcuq7lndh6tzq1odh available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `LambdaVpcMultiAzCheck` | lambda-vpc-multi-az-check | `LAMBDA_VPC_MULTI_AZ_CHECK` | Control arn:aws:controlcatalog:::control/6fbksqcnurv1uuo69nekf29ge available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `MfaEnabledForIamConsoleAccess` | mfa-enabled-for-iam-console-access | `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS` | Control arn:aws:controlcatalog:::control/1fvktjhpo9wdpt3pjb2wsz7nt available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `MultiRegionCloudTrailEnabled` | multi-region-cloudtrail-enabled | `MULTI_REGION_CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/d5kdbugbadk3r481vtwnvoynv available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `OpensearchAccessControlEnabled` | opensearch-access-control-enabled | `OPENSEARCH_ACCESS_CONTROL_ENABLED` | Control arn:aws:controlcatalog:::control/ddbp3n81g63sq1c709vrl3zpu available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `OpensearchAuditLoggingEnabled` | opensearch-audit-logging-enabled | `OPENSEARCH_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3elcownqqfvlxp08rlz4r8fj available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `OpensearchDataNodeFaultTolerance` | opensearch-data-node-fault-tolerance | `OPENSEARCH_DATA_NODE_FAULT_TOLERANCE` | Control arn:aws:controlcatalog:::control/5qwm8ucjchckg6d37u06piga7 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `OpensearchEncryptedAtRest` | opensearch-encrypted-at-rest | `OPENSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/70u9gks728rcr33237rckvzbo available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `OpensearchHttpsRequired` | opensearch-https-required | `OPENSEARCH_HTTPS_REQUIRED` | Control arn:aws:controlcatalog:::control/b11dsp1kbt9r0e3wbju3sayip available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `OpensearchInVpcOnly` | opensearch-in-vpc-only | `OPENSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/eii6ethb01dgch5ruy0ycag5g available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `OpensearchLogsToCloudwatch` | opensearch-logs-to-cloudwatch | `OPENSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/busl8v9ammpova2fu55ho38xr available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `OpensearchNodeToNodeEncryptionCheck` | opensearch-node-to-node-encryption-check | `OPENSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/6zhndmw4dunmhrc0kgb7hbs4q available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsClusterMultiAzEnabled` | rds-cluster-multi-az-enabled | `RDS_CLUSTER_MULTI_AZ_ENABLED` | Control arn:aws:controlcatalog:::control/4riakbawonwv6y4kfjj1y0lsq available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsInBackupPlan` | rds-in-backup-plan | `RDS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/65zs7yhokrozr3ejpr072fj2r available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsInstanceIamAuthenticationEnabled` | rds-instance-iam-authentication-enabled | `RDS_INSTANCE_IAM_AUTHENTICATION_ENABLED` | Control arn:aws:controlcatalog:::control/79pdo9ibh5vu7zjv87yymetc3 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsInstancePublicAccessCheck` | rds-instance-public-access-check | `RDS_INSTANCE_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/4jc77cq1lcr7g64xywwypykv8 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsLoggingEnabled` | rds-logging-enabled | `RDS_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3a7k1z5o943itc77t9ekmnykr available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsMultiAzSupport` | rds-multi-az-support | `RDS_MULTI_AZ_SUPPORT` | Control arn:aws:controlcatalog:::control/uoq8qmmfrrflt27ud1nb5cc7 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsSnapshotEncrypted` | rds-snapshot-encrypted | `RDS_SNAPSHOT_ENCRYPTED` | Control arn:aws:controlcatalog:::control/84hd48gyrb6e5ribkmsoub44c available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsSnapshotsPublicProhibited` | rds-snapshots-public-prohibited | `RDS_SNAPSHOTS_PUBLIC_PROHIBITED` | Control arn:aws:controlcatalog:::control/1h4eyqyyonp19dlrreqf1i3w0 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RdsStorageEncrypted` | rds-storage-encrypted | `RDS_STORAGE_ENCRYPTED` | Control arn:aws:controlcatalog:::control/e34kieahgkm0lggs5g0s412jt available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RedshiftAuditLoggingEnabled` | redshift-audit-logging-enabled | `REDSHIFT_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/adj33e6m5rftzqprcwpkyp5op available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RedshiftBackupEnabled` | redshift-backup-enabled | `REDSHIFT_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/5raetjvvorzp8ch7z179frg7i available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RedshiftClusterPublicAccessCheck` | redshift-cluster-public-access-check | `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/1oxkwnc4hwhi2ndv6ekwy7np7 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RedshiftRequireTlsSsl` | redshift-require-tls-ssl | `REDSHIFT_REQUIRE_TLS_SSL` | Control arn:aws:controlcatalog:::control/dfbp3c8jerraflh2g68427p4k available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RestrictedIncomingTraffic` | restricted-common-ports | `RESTRICTED_INCOMING_TRAFFIC` | Control arn:aws:controlcatalog:::control/df2ta5ytg2zatj1q7y5e09u32 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RootAccountHardwareMfaEnabled` | root-account-hardware-mfa-enabled | `ROOT_ACCOUNT_HARDWARE_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/227ph3vim64tdwv5mfagjd22r available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `RootAccountMfaEnabled` | root-account-mfa-enabled | `ROOT_ACCOUNT_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/24izmu4k16gv9tvd7sexnyrfy available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `S3AccountLevelPublicAccessBlocksPeriodic` | s3-account-level-public-access-blocks-periodic | `S3_ACCOUNT_LEVEL_PUBLIC_ACCESS_BLOCKS_PERIODIC` | Control arn:aws:controlcatalog:::control/6wmutsohbkwhfw6sf7cbt5e81 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `S3BucketAclProhibited` | s3-bucket-acl-prohibited | `S3_BUCKET_ACL_PROHIBITED` | Control arn:aws:controlcatalog:::control/b8a1se57djwbr7y1vmk45gs4e available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `S3BucketLoggingEnabled` | s3-bucket-logging-enabled | `S3_BUCKET_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/bd9d97ndoue5lss1zjjiecle4 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `S3BucketSslRequestsOnly` | s3-bucket-ssl-requests-only | `S3_BUCKET_SSL_REQUESTS_ONLY` | Control arn:aws:controlcatalog:::control/e5efjudq0b347dgxn86o8fg2o available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `S3DefaultEncryptionKms` | s3-default-encryption-kms | `S3_DEFAULT_ENCRYPTION_KMS` | Control arn:aws:controlcatalog:::control/733aqnvt31s52f1avti1exmx2 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `S3LifecyclePolicyCheck` | s3-lifecycle-policy-check | `S3_LIFECYCLE_POLICY_CHECK` | Control arn:aws:controlcatalog:::control/ecvl63cyjjipix4cl2cqou63d available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SagemakerEndpointConfigurationKmsKeyConfigured` | sagemaker-endpoint-configuration-kms-key-configured | `SAGEMAKER_ENDPOINT_CONFIGURATION_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/i4cdcl01auws2k0z9x9nt0ka available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SagemakerNotebookInstanceKmsKeyConfigured` | sagemaker-notebook-instance-kms-key-configured | `SAGEMAKER_NOTEBOOK_INSTANCE_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/3b7ib9mi87kcw90atgx2nboax available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SagemakerNotebookNoDirectInternetAccess` | sagemaker-notebook-no-direct-internet-access | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS` | Control arn:aws:controlcatalog:::control/66gfl06uj1v999z53szvu0exa available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SecretsmanagerRotationEnabledCheck` | secretsmanager-rotation-enabled-check | `SECRETSMANAGER_ROTATION_ENABLED_CHECK` | Control arn:aws:controlcatalog:::control/4tf01viblttjxqhu35yz90vw1 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SecretsmanagerScheduledRotationSuccessCheck` | secretsmanager-scheduled-rotation-success-check | `SECRETSMANAGER_SCHEDULED_ROTATION_SUCCESS_CHECK` | Control arn:aws:controlcatalog:::control/4o0knzleua6blz3tcsdsp07f9 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SecretsmanagerSecretUnused` | secretsmanager-secret-unused | `SECRETSMANAGER_SECRET_UNUSED` | Control arn:aws:controlcatalog:::control/cyhjhc3mpovjzguuvlzsneso3 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SecretsmanagerUsingCmk` | secretsmanager-using-cmk | `SECRETSMANAGER_USING_CMK` | Control arn:aws:controlcatalog:::control/cvyb00yl82opa9octif63s9b1 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SecurityhubEnabled` | securityhub-enabled | `SECURITYHUB_ENABLED` | Control arn:aws:controlcatalog:::control/1klk5z4sby5l0cfx65dmq2dsk available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `SnsEncryptedKms` | sns-encrypted-kms | `SNS_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/bn8ygh3zsy33drdeojmu09a4z available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `VpcDefaultSecurityGroupClosed` | vpc-default-security-group-closed | `VPC_DEFAULT_SECURITY_GROUP_CLOSED` | Control arn:aws:controlcatalog:::control/3ucly6t3j33t5zhbzy45l619n available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `VpcFlowLogsEnabled` | vpc-flow-logs-enabled | `VPC_FLOW_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/22484xhzccf9twis5gmdt7uic available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `VpcSgOpenOnlyToAuthorizedPorts` | vpc-sg-open-only-to-authorized-ports | `VPC_SG_OPEN_ONLY_TO_AUTHORIZED_PORTS` | Control arn:aws:controlcatalog:::control/csnvrw7mgr6rhsxaubf2tjvor available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `WafRegionalRuleNotEmpty` | waf-regional-rule-not-empty | `WAF_REGIONAL_RULE_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/7c7tc9pzwk0lwdy8uk8u3f2nw available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `WafRegionalRulegroupNotEmpty` | waf-regional-rulegroup-not-empty | `WAF_REGIONAL_RULEGROUP_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/33ix93zlvcyz8b6xjizbmak94 available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `WafRegionalWebaclNotEmpty` | waf-regional-webacl-not-empty | `WAF_REGIONAL_WEBACL_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/88otqyypf6r0bj8g2tk4ysv5a available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
| `Wafv2LoggingEnabled` | wafv2-logging-enabled | `WAFV2_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/e2295tj5r7h3b8s220ma33bxd available in eu-central-1 per ctrlcat snapshot 2026-12-09. |
