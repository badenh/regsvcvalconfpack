# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T05:29:30+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-RBI-MasterDirection.yaml`
- **input_sha256**: `7cd25af0f0b51f28415fed4f015f4c6d34cf01a283473aba24218df7543cb10f`
- **target_region**: `ap-south-2`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-RBI-MasterDirection.yaml', 'target': 'ap-south-2', 'analysis': 'out/rbi__ap-south-2.md', 'analysis_format': 'both', 'output': 'out/rbi__ap-south-2.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 79 |
| BLOCKED | 39 |
| LIKELY_DEPLOYABLE | 3 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 2 |
| CUSTOM | 0 |
| TOTAL | 123 |

## BLOCKED (39)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AuroraResourcesProtectedByBackupPlan` | aurora-resources-protected-by-backup-plan | `AURORA_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/5v9l25gsxucfgiowfbp5ixh7y not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `BackupPlanMinFrequencyAndMinRetentionCheck` | backup-plan-min-frequency-and-min-retention-check | `BACKUP_PLAN_MIN_FREQUENCY_AND_MIN_RETENTION_CHECK` | Control arn:aws:controlcatalog:::control/dagreqi0i3fitenunuuo4q64t not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `BackupRecoveryPointManualDeletionDisabled` | backup-recovery-point-manual-deletion-disabled | `BACKUP_RECOVERY_POINT_MANUAL_DELETION_DISABLED` | Control arn:aws:controlcatalog:::control/d1wltz1jx8c4aok5062g4kzz3 not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `BackupRecoveryPointMinimumRetentionCheck` | backup-recovery-point-minimum-retention-check | `BACKUP_RECOVERY_POINT_MINIMUM_RETENTION_CHECK` | Control arn:aws:controlcatalog:::control/m7a5gbdf08wg2o0en010mkng not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `BeanstalkEnhancedHealthReportingEnabled` | beanstalk-enhanced-health-reporting-enabled | `BEANSTALK_ENHANCED_HEALTH_REPORTING_ENABLED` | Control arn:aws:controlcatalog:::control/dw4ny8jtkvna1j52wkfahm0c5 not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `DmsReplicationNotPublic` | dms-replication-not-public | `DMS_REPLICATION_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dekrrxbiux86m6jdowdsbamze not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbInBackupPlan` | dynamodb-in-backup-plan | `DYNAMODB_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dm91qhaj7bjtyrovbq0szj49u not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbThroughputLimitCheck` | dynamodb-throughput-limit-check | `DYNAMODB_THROUGHPUT_LIMIT_CHECK` | Control arn:aws:controlcatalog:::control/e962xnnuz3i5h3018afnpet2c not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EbsInBackupPlan` | ebs-in-backup-plan | `EBS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/129gcq7rggc9ej3wpxym6renr not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceProfileAttached` | ec2-instance-profile-attached | `EC2_INSTANCE_PROFILE_ATTACHED` | Control arn:aws:controlcatalog:::control/f31dtpeonlx0amimdud6i2pmd not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstanceAssociationComplianceStatusCheck` | ec2-managedinstance-association-compliance-status-check | `EC2_MANAGEDINSTANCE_ASSOCIATION_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/23cehjs5sagfqbdqtwk6tf8xd not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstancePatchComplianceStatusCheck` | ec2-managedinstance-patch-compliance-status-check | `EC2_MANAGEDINSTANCE_PATCH_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/9x8bliurtv4otol02qs02pgrf not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2ResourcesProtectedByBackupPlan` | ec2-resources-protected-by-backup-plan | `EC2_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/aqh482zxh1libhd8e5pff5r1w not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EcsTaskDefinitionNonrootUser` | ecs-task-definition-nonroot-user | `ECS_TASK_DEFINITION_NONROOT_USER` | Control arn:aws:controlcatalog:::control/b1g22d0xhjkzfe0sic93z2or7 not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchInVpcOnly` | elasticsearch-in-vpc-only | `ELASTICSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/2civrte1w8tqff4vbtzdl4abq not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Elbv2AcmCertificateRequired` | elbv2-acm-certificate-required | `ELBV2_ACM_CERTIFICATE_REQUIRED` | Control arn:aws:controlcatalog:::control/aazzef7lptl5umta6690p6u5c not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EmrMasterNoPublicIp` | emr-master-no-public-ip | `EMR_MASTER_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/5cnql6so7p7bs0khdjodjr9e2 not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `FsxResourcesProtectedByBackupPlan` | fsx-resources-protected-by-backup-plan | `FSX_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dc149jeebb30fim1ggic29kgq not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamGroupHasUsersCheck` | iam-group-has-users-check | `IAM_GROUP_HAS_USERS_CHECK` | Control arn:aws:controlcatalog:::control/3jw8po9x95lr2nob65iaqhqir not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamNoInlinePolicyCheck` | iam-no-inline-policy-check | `IAM_NO_INLINE_POLICY_CHECK` | Control arn:aws:controlcatalog:::control/bi738zni6ovf9d6dagobqtk6g not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithAdminAccess` | iam-policy-no-statements-with-admin-access | `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` | Control arn:aws:controlcatalog:::control/byrg7iwyl4azhecyhqtq8ocw1 not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithFullAccess` | iam-policy-no-statements-with-full-access | `IAM_POLICY_NO_STATEMENTS_WITH_FULL_ACCESS` | Control arn:aws:controlcatalog:::control/1y2qzm1bd1pnickalkqh0613s not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserGroupMembershipCheck` | iam-user-group-membership-check | `IAM_USER_GROUP_MEMBERSHIP_CHECK` | Control arn:aws:controlcatalog:::control/36e8sbe5pvii5djj6ladnb4kj not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserMfaEnabled` | iam-user-mfa-enabled | `IAM_USER_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/7z1uzm6s8qk7ym7m0sm56cq0u not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserNoPoliciesCheck` | iam-user-no-policies-check | `IAM_USER_NO_POLICIES_CHECK` | Control arn:aws:controlcatalog:::control/edlyctp7fji2loww5ndk0ym5w not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `InternetGatewayAuthorizedVpcOnly` | internet-gateway-authorized-vpc-only | `INTERNET_GATEWAY_AUTHORIZED_VPC_ONLY` | Control arn:aws:controlcatalog:::control/1d908j9c0qtyr5vq7mora1ht2 not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaConcurrencyCheck` | lambda-concurrency-check | `LAMBDA_CONCURRENCY_CHECK` | Control arn:aws:controlcatalog:::control/a8kv9idlfwwes0ms50f5nv3vv not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `MfaEnabledForIamConsoleAccess` | mfa-enabled-for-iam-console-access | `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS` | Control arn:aws:controlcatalog:::control/1fvktjhpo9wdpt3pjb2wsz7nt not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchHttpsRequired` | opensearch-https-required | `OPENSEARCH_HTTPS_REQUIRED` | Control arn:aws:controlcatalog:::control/b11dsp1kbt9r0e3wbju3sayip not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchInVpcOnly` | opensearch-in-vpc-only | `OPENSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/eii6ethb01dgch5ruy0ycag5g not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchLogsToCloudwatch` | opensearch-logs-to-cloudwatch | `OPENSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/busl8v9ammpova2fu55ho38xr not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInBackupPlan` | rds-in-backup-plan | `RDS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/65zs7yhokrozr3ejpr072fj2r not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstancePublicAccessCheck` | rds-instance-public-access-check | `RDS_INSTANCE_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/4jc77cq1lcr7g64xywwypykv8 not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftAuditLoggingEnabled` | redshift-audit-logging-enabled | `REDSHIFT_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/adj33e6m5rftzqprcwpkyp5op not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftClusterPublicAccessCheck` | redshift-cluster-public-access-check | `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/1oxkwnc4hwhi2ndv6ekwy7np7 not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPolicyGranteeCheck` | s3-bucket-policy-grantee-check | `S3_BUCKET_POLICY_GRANTEE_CHECK` | Control arn:aws:controlcatalog:::control/6cxj9kl0x1rhagbipexjockey not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookNoDirectInternetAccess` | sagemaker-notebook-no-direct-internet-access | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS` | Control arn:aws:controlcatalog:::control/66gfl06uj1v999z53szvu0exa not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `SecurityhubEnabled` | securityhub-enabled | `SECURITYHUB_ENABLED` | Control arn:aws:controlcatalog:::control/1klk5z4sby5l0cfx65dmq2dsk not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Wafv2LoggingEnabled` | wafv2-logging-enabled | `WAFV2_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/e2295tj5r7h3b8s220ma33bxd not available in ap-south-2 per ctrlcat snapshot 2026-12-29. |

## UNKNOWN (2)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AccessKeysRotated` | access-keys-rotated | `ACCESS_KEYS_ROTATED` | SourceIdentifier 'ACCESS_KEYS_ROTATED' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (3)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `InstancesInVpc` | ec2-instances-in-vpc | `INSTANCES_IN_VPC` | SourceIdentifier 'INSTANCES_IN_VPC' not in Control Catalog; service 'ec2' inferred from scope has 105 catalog controls available in ap-south-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterConfigurationCheck` | redshift-cluster-configuration-check | `REDSHIFT_CLUSTER_CONFIGURATION_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_CONFIGURATION_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 28 catalog controls available in ap-south-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterMaintenancesettingsCheck` | redshift-cluster-maintenancesettings-check | `REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 28 catalog controls available in ap-south-2 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (79)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AcmCertificateExpirationCheck` | acm-certificate-expiration-check | `ACM_CERTIFICATE_EXPIRATION_CHECK` | Control arn:aws:controlcatalog:::control/a6kwsgw65ayxiqg7dhzbz2n7w available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpDropInvalidHeaderEnabled` | alb-http-drop-invalid-header-enabled | `ALB_HTTP_DROP_INVALID_HEADER_ENABLED` | Control arn:aws:controlcatalog:::control/3zmcr7k70jd9p67y5h1gksa26 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpToHttpsRedirectionCheck` | alb-http-to-https-redirection-check | `ALB_HTTP_TO_HTTPS_REDIRECTION_CHECK` | Control arn:aws:controlcatalog:::control/al4qqb9eufjozqgn8bbxxwg1p available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `AlbWafEnabled` | alb-waf-enabled | `ALB_WAF_ENABLED` | Control arn:aws:controlcatalog:::control/cbjkljv39xm9pnuitpntsm4xd available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwExecutionLoggingEnabled` | api-gw-execution-logging-enabled | `API_GW_EXECUTION_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/aayte0p9vah5rp97z6yfbytl2 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwSslEnabled` | api-gw-ssl-enabled | `API_GW_SSL_ENABLED` | Control arn:aws:controlcatalog:::control/elhhqhejew66ubuqpf8ankj1n available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `AutoscalingGroupElbHealthcheckRequired` | autoscaling-group-elb-healthcheck-required | `AUTOSCALING_GROUP_ELB_HEALTHCHECK_REQUIRED` | Control arn:aws:controlcatalog:::control/67ddhxlwnbbh3y9b1t63uhq7t available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `AutoscalingLaunchConfigPublicIpDisabled` | autoscaling-launch-config-public-ip-disabled | `AUTOSCALING_LAUNCH_CONFIG_PUBLIC_IP_DISABLED` | Control arn:aws:controlcatalog:::control/aemn4s3hxv9erree434pvjboi available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ClbMultipleAz` | clb-multiple-az | `CLB_MULTIPLE_AZ` | Control arn:aws:controlcatalog:::control/dluqcbql2n5lgummqhdfjdntg available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailCloudWatchLogsEnabled` | cloud-trail-cloud-watch-logs-enabled | `CLOUD_TRAIL_CLOUD_WATCH_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/9vnj728czsv4m6pflfqt21bw2 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailEnabled` | cloudtrail-enabled | `CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/8sdhbqfe2fsmh3b1i2b24xaic available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailS3DataeventsEnabled` | cloudtrail-s3-dataevents-enabled | `CLOUDTRAIL_S3_DATAEVENTS_ENABLED` | Control arn:aws:controlcatalog:::control/1m3wi9y66gi199vwyqmu4lm4l available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `CmkBackingKeyRotationEnabled` | cmk-backing-key-rotation-enabled | `CMK_BACKING_KEY_ROTATION_ENABLED` | Control arn:aws:controlcatalog:::control/7305ygy72ra2amwqjl1bqrmrw available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `CodebuildProjectLoggingEnabled` | codebuild-project-logging-enabled | `CODEBUILD_PROJECT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/7s8cuo8eq3xclllqww29aqqb8 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `CwLoggroupRetentionPeriodCheck` | cw-loggroup-retention-period-check | `CW_LOGGROUP_RETENTION_PERIOD_CHECK` | Control arn:aws:controlcatalog:::control/br8f3rbgtez3tn85jjem3nom available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `DbInstanceBackupEnabled` | db-instance-backup-enabled | `DB_INSTANCE_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/898hwfqbuq680d6e3gpzwilht available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbAutoscalingEnabled` | dynamodb-autoscaling-enabled | `DYNAMODB_AUTOSCALING_ENABLED` | Control arn:aws:controlcatalog:::control/55i15zi1ernedla1x1ymgz3gb available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbPitrEnabled` | dynamodb-pitr-enabled | `DYNAMODB_PITR_ENABLED` | Control arn:aws:controlcatalog:::control/84nv76hw5unav96w8dhvnx5pw available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EbsOptimizedInstance` | ebs-optimized-instance | `EBS_OPTIMIZED_INSTANCE` | Control arn:aws:controlcatalog:::control/2j9gjxqfo040xtx8kd1jf4ni6 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EbsSnapshotPublicRestorableCheck` | ebs-snapshot-public-restorable-check | `EBS_SNAPSHOT_PUBLIC_RESTORABLE_CHECK` | Control arn:aws:controlcatalog:::control/87qo8rsoettjrxjevmjqcw1tu available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceDetailedMonitoringEnabled` | ec2-instance-detailed-monitoring-enabled | `EC2_INSTANCE_DETAILED_MONITORING_ENABLED` | Control arn:aws:controlcatalog:::control/27lgd3oknluio5kzcl324kr0d available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceManagedBySsm` | ec2-instance-managed-by-systems-manager | `EC2_INSTANCE_MANAGED_BY_SSM` | Control arn:aws:controlcatalog:::control/4umpryrg5l61yhv1ixcdou0ma available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceNoPublicIp` | ec2-instance-no-public-ip | `EC2_INSTANCE_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/4v7xtm83uvvyulk1wwpm4qm3s available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2StoppedInstance` | ec2-stopped-instance | `EC2_STOPPED_INSTANCE` | Control arn:aws:controlcatalog:::control/p4p444b6723e9aqe2pi4tdh available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2VolumeInuseCheck` | ec2-volume-inuse-check | `EC2_VOLUME_INUSE_CHECK` | Control arn:aws:controlcatalog:::control/8c3i4catfgmyy1e19476v06rr available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EcrPrivateTagImmutabilityEnabled` | ecr-private-tag-immutability-enabled | `ECR_PRIVATE_TAG_IMMUTABILITY_ENABLED` | Control arn:aws:controlcatalog:::control/8pq403aptcmfop6zz8apva0ev available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EfsAccessPointEnforceRootDirectory` | efs-access-point-enforce-root-directory | `EFS_ACCESS_POINT_ENFORCE_ROOT_DIRECTORY` | Control arn:aws:controlcatalog:::control/110ut5q8qpnl7xpegp1h3l6he available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EfsAccessPointEnforceUserIdentity` | efs-access-point-enforce-user-identity | `EFS_ACCESS_POINT_ENFORCE_USER_IDENTITY` | Control arn:aws:controlcatalog:::control/ah3x6zmzlhwmxsliu037dw9pu available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EfsInBackupPlan` | efs-in-backup-plan | `EFS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/d7tno6cknpf28fwxv732m7kou available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticBeanstalkManagedUpdatesEnabled` | elastic-beanstalk-managed-updates-enabled | `ELASTIC_BEANSTALK_MANAGED_UPDATES_ENABLED` | Control arn:aws:controlcatalog:::control/c6t4ikrmm22akjz243rjar3zf available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticacheRedisClusterAutomaticBackupCheck` | elasticache-redis-cluster-automatic-backup-check | `ELASTICACHE_REDIS_CLUSTER_AUTOMATIC_BACKUP_CHECK` | Control arn:aws:controlcatalog:::control/b49lm4qbixknybu7iouqvk06e available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchLogsToCloudwatch` | elasticsearch-logs-to-cloudwatch | `ELASTICSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/c2ziaexqoadwgu1ag4fy3jiub available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElbAcmCertificateRequired` | elb-acm-certificate-required | `ELB_ACM_CERTIFICATE_REQUIRED` | Control arn:aws:controlcatalog:::control/1e98pqwnhavm1drjqn1sc8mnr available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElbCrossZoneLoadBalancingEnabled` | elb-cross-zone-load-balancing-enabled | `ELB_CROSS_ZONE_LOAD_BALANCING_ENABLED` | Control arn:aws:controlcatalog:::control/5lxgd9myiavljcmdrcwpzssou available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElbDeletionProtectionEnabled` | elb-deletion-protection-enabled | `ELB_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/69gdl4q17ex3graa3g2xjajro available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElbLoggingEnabled` | elb-logging-enabled | `ELB_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/8abhdcvu10syqrdyfgr2300px available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `ElbTlsHttpsListenersOnly` | elb-tls-https-listeners-only | `ELB_TLS_HTTPS_LISTENERS_ONLY` | Control arn:aws:controlcatalog:::control/7laz29268m0wkplaj7z2fxxl available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `Elbv2MultipleAz` | elbv2-multiple-az | `ELBV2_MULTIPLE_AZ` | Control arn:aws:controlcatalog:::control/au753k848924ler17ha89todl available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `EmrKerberosEnabled` | emr-kerberos-enabled | `EMR_KERBEROS_ENABLED` | Control arn:aws:controlcatalog:::control/4cunuftsudepk2g3243rpctmc available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyEnabledCentralized` | guardduty-enabled-centralized | `GUARDDUTY_ENABLED_CENTRALIZED` | Control arn:aws:controlcatalog:::control/9xv17a25orapqa36e19o5b8lp available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyNonArchivedFindings` | guardduty-non-archived-findings | `GUARDDUTY_NON_ARCHIVED_FINDINGS` | Control arn:aws:controlcatalog:::control/dapfipucxch2ujdmluzeiunbb available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamPasswordPolicy` | iam-password-policy | `IAM_PASSWORD_POLICY` | Control arn:aws:controlcatalog:::control/dmb52g7tw004w9iede1pgb1fj available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `IncomingSshDisabled` | restricted-ssh | `INCOMING_SSH_DISABLED` | Control arn:aws:controlcatalog:::control/6rilu41n0gb9w6mxrkyewoer4 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaDlqCheck` | lambda-dlq-check | `LAMBDA_DLQ_CHECK` | Control arn:aws:controlcatalog:::control/dkpf1f6xw11dvtzzhrt1aa1cs available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaFunctionPublicAccessProhibited` | lambda-function-public-access-prohibited | `LAMBDA_FUNCTION_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/b2gzofz99eb7nsuj5g8wcimse available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaInsideVpc` | lambda-inside-vpc | `LAMBDA_INSIDE_VPC` | Control arn:aws:controlcatalog:::control/jy5yd51dcuq7lndh6tzq1odh available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaVpcMultiAzCheck` | lambda-vpc-multi-az-check | `LAMBDA_VPC_MULTI_AZ_CHECK` | Control arn:aws:controlcatalog:::control/6fbksqcnurv1uuo69nekf29ge available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `MultiRegionCloudTrailEnabled` | multi-region-cloudtrail-enabled | `MULTI_REGION_CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/d5kdbugbadk3r481vtwnvoynv available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsAutomaticMinorVersionUpgradeEnabled` | rds-automatic-minor-version-upgrade-enabled | `RDS_AUTOMATIC_MINOR_VERSION_UPGRADE_ENABLED` | Control arn:aws:controlcatalog:::control/6ws6s5qbu95djrng4qa5kvdtx available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsEnhancedMonitoringEnabled` | rds-enhanced-monitoring-enabled | `RDS_ENHANCED_MONITORING_ENABLED` | Control arn:aws:controlcatalog:::control/do409wxz0xclk1rdfnmfnvshi available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstanceDeletionProtectionEnabled` | rds-instance-deletion-protection-enabled | `RDS_INSTANCE_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/dvh6tu4zkh9fhkn7xzek0tr14 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsLoggingEnabled` | rds-logging-enabled | `RDS_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3a7k1z5o943itc77t9ekmnykr available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsMultiAzSupport` | rds-multi-az-support | `RDS_MULTI_AZ_SUPPORT` | Control arn:aws:controlcatalog:::control/uoq8qmmfrrflt27ud1nb5cc7 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsClusterMultiAzEnabled` | rds-cluster-multi-az-enabled | `RDS_CLUSTER_MULTI_AZ_ENABLED` | Control arn:aws:controlcatalog:::control/4riakbawonwv6y4kfjj1y0lsq available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotsPublicProhibited` | rds-snapshots-public-prohibited | `RDS_SNAPSHOTS_PUBLIC_PROHIBITED` | Control arn:aws:controlcatalog:::control/1h4eyqyyonp19dlrreqf1i3w0 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftBackupEnabled` | redshift-backup-enabled | `REDSHIFT_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/5raetjvvorzp8ch7z179frg7i available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftRequireTlsSsl` | redshift-require-tls-ssl | `REDSHIFT_REQUIRE_TLS_SSL` | Control arn:aws:controlcatalog:::control/dfbp3c8jerraflh2g68427p4k available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RestrictedIncomingTraffic` | restricted-common-ports | `RESTRICTED_INCOMING_TRAFFIC` | Control arn:aws:controlcatalog:::control/df2ta5ytg2zatj1q7y5e09u32 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RootAccountHardwareMfaEnabled` | root-account-hardware-mfa-enabled | `ROOT_ACCOUNT_HARDWARE_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/227ph3vim64tdwv5mfagjd22r available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `RootAccountMfaEnabled` | root-account-mfa-enabled | `ROOT_ACCOUNT_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/24izmu4k16gv9tvd7sexnyrfy available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3AccountLevelPublicAccessBlocksPeriodic` | s3-account-level-public-access-blocks-periodic | `S3_ACCOUNT_LEVEL_PUBLIC_ACCESS_BLOCKS_PERIODIC` | Control arn:aws:controlcatalog:::control/6wmutsohbkwhfw6sf7cbt5e81 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketAclProhibited` | s3-bucket-acl-prohibited | `S3_BUCKET_ACL_PROHIBITED` | Control arn:aws:controlcatalog:::control/b8a1se57djwbr7y1vmk45gs4e available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketDefaultLockEnabled` | s3-bucket-default-lock-enabled | `S3_BUCKET_DEFAULT_LOCK_ENABLED` | Control arn:aws:controlcatalog:::control/ekmem2ri1kf0s2ff4gfcdfkyh available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketLevelPublicAccessProhibited` | s3-bucket-level-public-access-prohibited | `S3_BUCKET_LEVEL_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/2i4ram4ies12xq8qqfu4sj959 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketLoggingEnabled` | s3-bucket-logging-enabled | `S3_BUCKET_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/bd9d97ndoue5lss1zjjiecle4 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicReadProhibited` | s3-bucket-public-read-prohibited | `S3_BUCKET_PUBLIC_READ_PROHIBITED` | Control arn:aws:controlcatalog:::control/8sw3pbid15t9cbww8d2w2qwgf available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicWriteProhibited` | s3-bucket-public-write-prohibited | `S3_BUCKET_PUBLIC_WRITE_PROHIBITED` | Control arn:aws:controlcatalog:::control/9j9nwxj789d82sypnukhyyowy available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketReplicationEnabled` | s3-bucket-replication-enabled | `S3_BUCKET_REPLICATION_ENABLED` | Control arn:aws:controlcatalog:::control/1b5pd15ptedn8ojscxjla3dsc available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketSslRequestsOnly` | s3-bucket-ssl-requests-only | `S3_BUCKET_SSL_REQUESTS_ONLY` | Control arn:aws:controlcatalog:::control/e5efjudq0b347dgxn86o8fg2o available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketVersioningEnabled` | s3-bucket-versioning-enabled | `S3_BUCKET_VERSIONING_ENABLED` | Control arn:aws:controlcatalog:::control/e7pjiyz7qwijz4hvngvnsa61g available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `SecretsmanagerRotationEnabledCheck` | secretsmanager-rotation-enabled-check | `SECRETSMANAGER_ROTATION_ENABLED_CHECK` | Control arn:aws:controlcatalog:::control/4tf01viblttjxqhu35yz90vw1 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `SecretsmanagerScheduledRotationSuccessCheck` | secretsmanager-scheduled-rotation-success-check | `SECRETSMANAGER_SCHEDULED_ROTATION_SUCCESS_CHECK` | Control arn:aws:controlcatalog:::control/4o0knzleua6blz3tcsdsp07f9 available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `SsmDocumentNotPublic` | ssm-document-not-public | `SSM_DOCUMENT_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dfanrd8y5p7oj8fjyugqnakfr available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `SubnetAutoAssignPublicIpDisabled` | subnet-auto-assign-public-ip-disabled | `SUBNET_AUTO_ASSIGN_PUBLIC_IP_DISABLED` | Control arn:aws:controlcatalog:::control/50z1ot237wl8u1lv5ufau6qqo available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `VpcDefaultSecurityGroupClosed` | vpc-default-security-group-closed | `VPC_DEFAULT_SECURITY_GROUP_CLOSED` | Control arn:aws:controlcatalog:::control/3ucly6t3j33t5zhbzy45l619n available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `VpcFlowLogsEnabled` | vpc-flow-logs-enabled | `VPC_FLOW_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/22484xhzccf9twis5gmdt7uic available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `VpcSgOpenOnlyToAuthorizedPorts` | vpc-sg-open-only-to-authorized-ports | `VPC_SG_OPEN_ONLY_TO_AUTHORIZED_PORTS` | Control arn:aws:controlcatalog:::control/csnvrw7mgr6rhsxaubf2tjvor available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
| `VpcVpn2TunnelsUp` | vpc-vpn-2-tunnels-up | `VPC_VPN_2_TUNNELS_UP` | Control arn:aws:controlcatalog:::control/60jvqmtgwqtikxb0hf1lt4iuw available in ap-south-2 per ctrlcat snapshot 2026-12-29. |
