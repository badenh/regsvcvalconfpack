# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T05:29:33+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-NCSC-CAF.yaml`
- **input_sha256**: `62d940bfdbf36272695e3b3b4e564b86fa24376560b627d33fbb34c8d9011572`
- **target_region**: `eu-west-2`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-NCSC-CAF.yaml', 'target': 'eu-west-2', 'analysis': 'out/ncsc-caf__eu-west-2.md', 'analysis_format': 'both', 'output': 'out/ncsc-caf__eu-west-2.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 115 |
| BLOCKED | 0 |
| LIKELY_DEPLOYABLE | 5 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 3 |
| CUSTOM | 0 |
| TOTAL | 123 |

## UNKNOWN (3)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `ResponsePlanExistsMaintained` | response-plan-exists-maintained | `AWS_CONFIG_PROCESS_CHECK` | SourceIdentifier 'AWS_CONFIG_PROCESS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `ResponsePlanTested` | response-plan-tested | `AWS_CONFIG_PROCESS_CHECK` | SourceIdentifier 'AWS_CONFIG_PROCESS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (5)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `CloudwatchAlarmActionCheck` | cloudwatch-alarm-action-check | `CLOUDWATCH_ALARM_ACTION_CHECK` | SourceIdentifier 'CLOUDWATCH_ALARM_ACTION_CHECK' not in Control Catalog; service 'cloudwatch' inferred from scope has 7 catalog controls available in eu-west-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `IamCustomerPolicyBlockedKmsActions` | iam-customer-policy-blocked-kms-actions | `IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 44 catalog controls available in eu-west-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `InstancesInVpc` | ec2-instances-in-vpc | `INSTANCES_IN_VPC` | SourceIdentifier 'INSTANCES_IN_VPC' not in Control Catalog; service 'ec2' inferred from scope has 154 catalog controls available in eu-west-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterConfigurationCheck` | redshift-cluster-configuration-check | `REDSHIFT_CLUSTER_CONFIGURATION_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_CONFIGURATION_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 37 catalog controls available in eu-west-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterMaintenancesettingsCheck` | redshift-cluster-maintenancesettings-check | `REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 37 catalog controls available in eu-west-2 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (115)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AcmCertificateExpirationCheck` | acm-certificate-expiration-check | `ACM_CERTIFICATE_EXPIRATION_CHECK` | Control arn:aws:controlcatalog:::control/a6kwsgw65ayxiqg7dhzbz2n7w available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpDropInvalidHeaderEnabled` | alb-http-drop-invalid-header-enabled | `ALB_HTTP_DROP_INVALID_HEADER_ENABLED` | Control arn:aws:controlcatalog:::control/3zmcr7k70jd9p67y5h1gksa26 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpToHttpsRedirectionCheck` | alb-http-to-https-redirection-check | `ALB_HTTP_TO_HTTPS_REDIRECTION_CHECK` | Control arn:aws:controlcatalog:::control/al4qqb9eufjozqgn8bbxxwg1p available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `AlbWafEnabled` | alb-waf-enabled | `ALB_WAF_ENABLED` | Control arn:aws:controlcatalog:::control/cbjkljv39xm9pnuitpntsm4xd available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwCacheEnabledAndEncrypted` | api-gw-cache-enabled-and-encrypted | `API_GW_CACHE_ENABLED_AND_ENCRYPTED` | Control arn:aws:controlcatalog:::control/8yfgv1as4flg600mdijhjyq69 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwExecutionLoggingEnabled` | api-gw-execution-logging-enabled | `API_GW_EXECUTION_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/aayte0p9vah5rp97z6yfbytl2 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `AutoscalingGroupElbHealthcheckRequired` | autoscaling-group-elb-healthcheck-required | `AUTOSCALING_GROUP_ELB_HEALTHCHECK_REQUIRED` | Control arn:aws:controlcatalog:::control/67ddhxlwnbbh3y9b1t63uhq7t available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailCloudWatchLogsEnabled` | cloud-trail-cloud-watch-logs-enabled | `CLOUD_TRAIL_CLOUD_WATCH_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/9vnj728czsv4m6pflfqt21bw2 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailEncryptionEnabled` | cloud-trail-encryption-enabled | `CLOUD_TRAIL_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/b5uo2i5cg3b32u00h3fx6fbrt available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailS3DataeventsEnabled` | cloudtrail-s3-dataevents-enabled | `CLOUDTRAIL_S3_DATAEVENTS_ENABLED` | Control arn:aws:controlcatalog:::control/1m3wi9y66gi199vwyqmu4lm4l available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailSecurityTrailEnabled` | cloudtrail-security-trail-enabled | `CLOUDTRAIL_SECURITY_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/ci7muk3pch8c7mmdkdd80dwum available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `CloudwatchLogGroupEncrypted` | cloudwatch-log-group-encrypted | `CLOUDWATCH_LOG_GROUP_ENCRYPTED` | Control arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrdo7mej available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `CmkBackingKeyRotationEnabled` | cmk-backing-key-rotation-enabled | `CMK_BACKING_KEY_ROTATION_ENABLED` | Control arn:aws:controlcatalog:::control/7305ygy72ra2amwqjl1bqrmrw available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `CodebuildProjectEnvironmentPrivilegedCheck` | codebuild-project-environment-privileged-check | `CODEBUILD_PROJECT_ENVIRONMENT_PRIVILEGED_CHECK` | Control arn:aws:controlcatalog:::control/b2ld0ruiijt1kgj7t8eom6xxm available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `CwLoggroupRetentionPeriodCheck` | cw-loggroup-retention-period-check | `CW_LOGGROUP_RETENTION_PERIOD_CHECK` | Control arn:aws:controlcatalog:::control/br8f3rbgtez3tn85jjem3nom available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `DbInstanceBackupEnabled` | db-instance-backup-enabled | `DB_INSTANCE_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/898hwfqbuq680d6e3gpzwilht available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `DmsReplicationNotPublic` | dms-replication-not-public | `DMS_REPLICATION_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dekrrxbiux86m6jdowdsbamze available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbAutoscalingEnabled` | dynamodb-autoscaling-enabled | `DYNAMODB_AUTOSCALING_ENABLED` | Control arn:aws:controlcatalog:::control/55i15zi1ernedla1x1ymgz3gb available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbInBackupPlan` | dynamodb-in-backup-plan | `DYNAMODB_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dm91qhaj7bjtyrovbq0szj49u available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbPitrEnabled` | dynamodb-pitr-enabled | `DYNAMODB_PITR_ENABLED` | Control arn:aws:controlcatalog:::control/84nv76hw5unav96w8dhvnx5pw available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbTableEncryptedKms` | dynamodb-table-encrypted-kms | `DYNAMODB_TABLE_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/a0ufrfbomg90qbskltuop262u available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbThroughputLimitCheck` | dynamodb-throughput-limit-check | `DYNAMODB_THROUGHPUT_LIMIT_CHECK` | Control arn:aws:controlcatalog:::control/e962xnnuz3i5h3018afnpet2c available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EbsInBackupPlan` | ebs-in-backup-plan | `EBS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/129gcq7rggc9ej3wpxym6renr available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EbsOptimizedInstance` | ebs-optimized-instance | `EBS_OPTIMIZED_INSTANCE` | Control arn:aws:controlcatalog:::control/2j9gjxqfo040xtx8kd1jf4ni6 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EbsSnapshotPublicRestorableCheck` | ebs-snapshot-public-restorable-check | `EBS_SNAPSHOT_PUBLIC_RESTORABLE_CHECK` | Control arn:aws:controlcatalog:::control/87qo8rsoettjrxjevmjqcw1tu available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2EbsEncryptionByDefault` | ec2-ebs-encryption-by-default | `EC2_EBS_ENCRYPTION_BY_DEFAULT` | Control arn:aws:controlcatalog:::control/do2podvuuqioqdro24fny7tbf available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2Imdsv2Check` | ec2-imdsv2-check | `EC2_IMDSV2_CHECK` | Control arn:aws:controlcatalog:::control/3ki3k37g4wid1qy6ztmyk8t8e available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceDetailedMonitoringEnabled` | ec2-instance-detailed-monitoring-enabled | `EC2_INSTANCE_DETAILED_MONITORING_ENABLED` | Control arn:aws:controlcatalog:::control/27lgd3oknluio5kzcl324kr0d available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceManagedBySsm` | ec2-instance-managed-by-systems-manager | `EC2_INSTANCE_MANAGED_BY_SSM` | Control arn:aws:controlcatalog:::control/4umpryrg5l61yhv1ixcdou0ma available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceNoPublicIp` | ec2-instance-no-public-ip | `EC2_INSTANCE_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/4v7xtm83uvvyulk1wwpm4qm3s available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceProfileAttached` | ec2-instance-profile-attached | `EC2_INSTANCE_PROFILE_ATTACHED` | Control arn:aws:controlcatalog:::control/f31dtpeonlx0amimdud6i2pmd available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstanceAssociationComplianceStatusCheck` | ec2-managedinstance-association-compliance-status-check | `EC2_MANAGEDINSTANCE_ASSOCIATION_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/23cehjs5sagfqbdqtwk6tf8xd available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstancePatchComplianceStatusCheck` | ec2-managedinstance-patch-compliance-status-check | `EC2_MANAGEDINSTANCE_PATCH_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/9x8bliurtv4otol02qs02pgrf available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2StoppedInstance` | ec2-stopped-instance | `EC2_STOPPED_INSTANCE` | Control arn:aws:controlcatalog:::control/p4p444b6723e9aqe2pi4tdh available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2VolumeInuseCheck` | ec2-volume-inuse-check | `EC2_VOLUME_INUSE_CHECK` | Control arn:aws:controlcatalog:::control/8c3i4catfgmyy1e19476v06rr available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EcsContainersNonprivileged` | ecs-containers-nonprivileged | `ECS_CONTAINERS_NONPRIVILEGED` | Control arn:aws:controlcatalog:::control/8oogda2bfzrsgtf39ud9afu78 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EcsContainersReadonlyAccess` | ecs-containers-readonly-access | `ECS_CONTAINERS_READONLY_ACCESS` | Control arn:aws:controlcatalog:::control/o97ps7jz77phulwdjbgous4m available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EcsTaskDefinitionNonrootUser` | ecs-task-definition-nonroot-user | `ECS_TASK_DEFINITION_NONROOT_USER` | Control arn:aws:controlcatalog:::control/b1g22d0xhjkzfe0sic93z2or7 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EfsAccessPointEnforceUserIdentity` | efs-access-point-enforce-user-identity | `EFS_ACCESS_POINT_ENFORCE_USER_IDENTITY` | Control arn:aws:controlcatalog:::control/ah3x6zmzlhwmxsliu037dw9pu available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EfsEncryptedCheck` | efs-encrypted-check | `EFS_ENCRYPTED_CHECK` | Control arn:aws:controlcatalog:::control/8qmzz7l2841u6bvwpkiug38ta available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EfsInBackupPlan` | efs-in-backup-plan | `EFS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/d7tno6cknpf28fwxv732m7kou available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EipAttached` | eip-attached | `EIP_ATTACHED` | Control arn:aws:controlcatalog:::control/91sn66egshnk7jeyn0k6p5z8q available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticacheRedisClusterAutomaticBackupCheck` | elasticache-redis-cluster-automatic-backup-check | `ELASTICACHE_REDIS_CLUSTER_AUTOMATIC_BACKUP_CHECK` | Control arn:aws:controlcatalog:::control/b49lm4qbixknybu7iouqvk06e available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchEncryptedAtRest` | elasticsearch-encrypted-at-rest | `ELASTICSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/1htmm2mdbikdwrhu5bv79cmlr available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchInVpcOnly` | elasticsearch-in-vpc-only | `ELASTICSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/2civrte1w8tqff4vbtzdl4abq available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchNodeToNodeEncryptionCheck` | elasticsearch-node-to-node-encryption-check | `ELASTICSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/e6hqqjlnxgc60q5iectnqc3r9 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElbAcmCertificateRequired` | elb-acm-certificate-required | `ELB_ACM_CERTIFICATE_REQUIRED` | Control arn:aws:controlcatalog:::control/1e98pqwnhavm1drjqn1sc8mnr available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElbCrossZoneLoadBalancingEnabled` | elb-cross-zone-load-balancing-enabled | `ELB_CROSS_ZONE_LOAD_BALANCING_ENABLED` | Control arn:aws:controlcatalog:::control/5lxgd9myiavljcmdrcwpzssou available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElbDeletionProtectionEnabled` | elb-deletion-protection-enabled | `ELB_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/69gdl4q17ex3graa3g2xjajro available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElbLoggingEnabled` | elb-logging-enabled | `ELB_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/8abhdcvu10syqrdyfgr2300px available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `ElbTlsHttpsListenersOnly` | elb-tls-https-listeners-only | `ELB_TLS_HTTPS_LISTENERS_ONLY` | Control arn:aws:controlcatalog:::control/7laz29268m0wkplaj7z2fxxl available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EmrKerberosEnabled` | emr-kerberos-enabled | `EMR_KERBEROS_ENABLED` | Control arn:aws:controlcatalog:::control/4cunuftsudepk2g3243rpctmc available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EmrMasterNoPublicIp` | emr-master-no-public-ip | `EMR_MASTER_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/5cnql6so7p7bs0khdjodjr9e2 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `EncryptedVolumes` | encrypted-volumes | `ENCRYPTED_VOLUMES` | Control arn:aws:controlcatalog:::control/503uicglhjkokaajywfpt6ros available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyEnabledCentralized` | guardduty-enabled-centralized | `GUARDDUTY_ENABLED_CENTRALIZED` | Control arn:aws:controlcatalog:::control/9xv17a25orapqa36e19o5b8lp available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyNonArchivedFindings` | guardduty-non-archived-findings | `GUARDDUTY_NON_ARCHIVED_FINDINGS` | Control arn:aws:controlcatalog:::control/dapfipucxch2ujdmluzeiunbb available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamGroupHasUsersCheck` | iam-group-has-users-check | `IAM_GROUP_HAS_USERS_CHECK` | Control arn:aws:controlcatalog:::control/3jw8po9x95lr2nob65iaqhqir available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamNoInlinePolicyCheck` | iam-no-inline-policy-check | `IAM_NO_INLINE_POLICY_CHECK` | Control arn:aws:controlcatalog:::control/bi738zni6ovf9d6dagobqtk6g available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamPasswordPolicy` | iam-password-policy | `IAM_PASSWORD_POLICY` | Control arn:aws:controlcatalog:::control/dmb52g7tw004w9iede1pgb1fj available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithAdminAccess` | iam-policy-no-statements-with-admin-access | `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` | Control arn:aws:controlcatalog:::control/byrg7iwyl4azhecyhqtq8ocw1 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithFullAccess` | iam-policy-no-statements-with-full-access | `IAM_POLICY_NO_STATEMENTS_WITH_FULL_ACCESS` | Control arn:aws:controlcatalog:::control/1y2qzm1bd1pnickalkqh0613s available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserGroupMembershipCheck` | iam-user-group-membership-check | `IAM_USER_GROUP_MEMBERSHIP_CHECK` | Control arn:aws:controlcatalog:::control/36e8sbe5pvii5djj6ladnb4kj available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserMfaEnabled` | iam-user-mfa-enabled | `IAM_USER_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/7z1uzm6s8qk7ym7m0sm56cq0u available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserNoPoliciesCheck` | iam-user-no-policies-check | `IAM_USER_NO_POLICIES_CHECK` | Control arn:aws:controlcatalog:::control/edlyctp7fji2loww5ndk0ym5w available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `IncomingSshDisabled` | restricted-ssh | `INCOMING_SSH_DISABLED` | Control arn:aws:controlcatalog:::control/6rilu41n0gb9w6mxrkyewoer4 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `InternetGatewayAuthorizedVpcOnly` | internet-gateway-authorized-vpc-only | `INTERNET_GATEWAY_AUTHORIZED_VPC_ONLY` | Control arn:aws:controlcatalog:::control/1d908j9c0qtyr5vq7mora1ht2 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `KmsCmkNotScheduledForDeletion` | kms-cmk-not-scheduled-for-deletion | `KMS_CMK_NOT_SCHEDULED_FOR_DELETION` | Control arn:aws:controlcatalog:::control/4kbh6euysu0ufxhdzh76kq6rd available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaConcurrencyCheck` | lambda-concurrency-check | `LAMBDA_CONCURRENCY_CHECK` | Control arn:aws:controlcatalog:::control/a8kv9idlfwwes0ms50f5nv3vv available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaDlqCheck` | lambda-dlq-check | `LAMBDA_DLQ_CHECK` | Control arn:aws:controlcatalog:::control/dkpf1f6xw11dvtzzhrt1aa1cs available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaFunctionPublicAccessProhibited` | lambda-function-public-access-prohibited | `LAMBDA_FUNCTION_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/b2gzofz99eb7nsuj5g8wcimse available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `LambdaInsideVpc` | lambda-inside-vpc | `LAMBDA_INSIDE_VPC` | Control arn:aws:controlcatalog:::control/jy5yd51dcuq7lndh6tzq1odh available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `MfaEnabledForIamConsoleAccess` | mfa-enabled-for-iam-console-access | `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS` | Control arn:aws:controlcatalog:::control/1fvktjhpo9wdpt3pjb2wsz7nt available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchAccessControlEnabled` | opensearch-access-control-enabled | `OPENSEARCH_ACCESS_CONTROL_ENABLED` | Control arn:aws:controlcatalog:::control/ddbp3n81g63sq1c709vrl3zpu available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchEncryptedAtRest` | opensearch-encrypted-at-rest | `OPENSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/70u9gks728rcr33237rckvzbo available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchInVpcOnly` | opensearch-in-vpc-only | `OPENSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/eii6ethb01dgch5ruy0ycag5g available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `OpensearchNodeToNodeEncryptionCheck` | opensearch-node-to-node-encryption-check | `OPENSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/6zhndmw4dunmhrc0kgb7hbs4q available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsEnhancedMonitoringEnabled` | rds-enhanced-monitoring-enabled | `RDS_ENHANCED_MONITORING_ENABLED` | Control arn:aws:controlcatalog:::control/do409wxz0xclk1rdfnmfnvshi available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInBackupPlan` | rds-in-backup-plan | `RDS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/65zs7yhokrozr3ejpr072fj2r available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstanceDeletionProtectionEnabled` | rds-instance-deletion-protection-enabled | `RDS_INSTANCE_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/dvh6tu4zkh9fhkn7xzek0tr14 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstancePublicAccessCheck` | rds-instance-public-access-check | `RDS_INSTANCE_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/4jc77cq1lcr7g64xywwypykv8 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsLoggingEnabled` | rds-logging-enabled | `RDS_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3a7k1z5o943itc77t9ekmnykr available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsMultiAzSupport` | rds-multi-az-support | `RDS_MULTI_AZ_SUPPORT` | Control arn:aws:controlcatalog:::control/uoq8qmmfrrflt27ud1nb5cc7 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsClusterMultiAzEnabled` | rds-cluster-multi-az-enabled | `RDS_CLUSTER_MULTI_AZ_ENABLED` | Control arn:aws:controlcatalog:::control/4riakbawonwv6y4kfjj1y0lsq available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotEncrypted` | rds-snapshot-encrypted | `RDS_SNAPSHOT_ENCRYPTED` | Control arn:aws:controlcatalog:::control/84hd48gyrb6e5ribkmsoub44c available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotsPublicProhibited` | rds-snapshots-public-prohibited | `RDS_SNAPSHOTS_PUBLIC_PROHIBITED` | Control arn:aws:controlcatalog:::control/1h4eyqyyonp19dlrreqf1i3w0 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RdsStorageEncrypted` | rds-storage-encrypted | `RDS_STORAGE_ENCRYPTED` | Control arn:aws:controlcatalog:::control/e34kieahgkm0lggs5g0s412jt available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftClusterPublicAccessCheck` | redshift-cluster-public-access-check | `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/1oxkwnc4hwhi2ndv6ekwy7np7 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftRequireTlsSsl` | redshift-require-tls-ssl | `REDSHIFT_REQUIRE_TLS_SSL` | Control arn:aws:controlcatalog:::control/dfbp3c8jerraflh2g68427p4k available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RestrictedIncomingTraffic` | restricted-common-ports | `RESTRICTED_INCOMING_TRAFFIC` | Control arn:aws:controlcatalog:::control/df2ta5ytg2zatj1q7y5e09u32 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RootAccountHardwareMfaEnabled` | root-account-hardware-mfa-enabled | `ROOT_ACCOUNT_HARDWARE_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/227ph3vim64tdwv5mfagjd22r available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `RootAccountMfaEnabled` | root-account-mfa-enabled | `ROOT_ACCOUNT_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/24izmu4k16gv9tvd7sexnyrfy available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3AccountLevelPublicAccessBlocksPeriodic` | s3-account-level-public-access-blocks-periodic | `S3_ACCOUNT_LEVEL_PUBLIC_ACCESS_BLOCKS_PERIODIC` | Control arn:aws:controlcatalog:::control/6wmutsohbkwhfw6sf7cbt5e81 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketDefaultLockEnabled` | s3-bucket-default-lock-enabled | `S3_BUCKET_DEFAULT_LOCK_ENABLED` | Control arn:aws:controlcatalog:::control/ekmem2ri1kf0s2ff4gfcdfkyh available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketLoggingEnabled` | s3-bucket-logging-enabled | `S3_BUCKET_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/bd9d97ndoue5lss1zjjiecle4 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPolicyGranteeCheck` | s3-bucket-policy-grantee-check | `S3_BUCKET_POLICY_GRANTEE_CHECK` | Control arn:aws:controlcatalog:::control/6cxj9kl0x1rhagbipexjockey available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicReadProhibited` | s3-bucket-public-read-prohibited | `S3_BUCKET_PUBLIC_READ_PROHIBITED` | Control arn:aws:controlcatalog:::control/8sw3pbid15t9cbww8d2w2qwgf available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicWriteProhibited` | s3-bucket-public-write-prohibited | `S3_BUCKET_PUBLIC_WRITE_PROHIBITED` | Control arn:aws:controlcatalog:::control/9j9nwxj789d82sypnukhyyowy available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketReplicationEnabled` | s3-bucket-replication-enabled | `S3_BUCKET_REPLICATION_ENABLED` | Control arn:aws:controlcatalog:::control/1b5pd15ptedn8ojscxjla3dsc available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketServerSideEncryptionEnabled` | s3-bucket-server-side-encryption-enabled | `S3_BUCKET_SERVER_SIDE_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/d4wgeffz6izrb627c2yb8nq8d available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketSslRequestsOnly` | s3-bucket-ssl-requests-only | `S3_BUCKET_SSL_REQUESTS_ONLY` | Control arn:aws:controlcatalog:::control/e5efjudq0b347dgxn86o8fg2o available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketVersioningEnabled` | s3-bucket-versioning-enabled | `S3_BUCKET_VERSIONING_ENABLED` | Control arn:aws:controlcatalog:::control/e7pjiyz7qwijz4hvngvnsa61g available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `S3EventNotificationsEnabled` | s3-event-notifications-enabled | `S3_EVENT_NOTIFICATIONS_ENABLED` | Control arn:aws:controlcatalog:::control/82tqvwxcg44szxjv4848ix8mx available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerEndpointConfigurationKmsKeyConfigured` | sagemaker-endpoint-configuration-kms-key-configured | `SAGEMAKER_ENDPOINT_CONFIGURATION_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/i4cdcl01auws2k0z9x9nt0ka available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookInstanceKmsKeyConfigured` | sagemaker-notebook-instance-kms-key-configured | `SAGEMAKER_NOTEBOOK_INSTANCE_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/3b7ib9mi87kcw90atgx2nboax available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookNoDirectInternetAccess` | sagemaker-notebook-no-direct-internet-access | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS` | Control arn:aws:controlcatalog:::control/66gfl06uj1v999z53szvu0exa available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `SecretsmanagerSecretUnused` | secretsmanager-secret-unused | `SECRETSMANAGER_SECRET_UNUSED` | Control arn:aws:controlcatalog:::control/cyhjhc3mpovjzguuvlzsneso3 available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `SecurityhubEnabled` | securityhub-enabled | `SECURITYHUB_ENABLED` | Control arn:aws:controlcatalog:::control/1klk5z4sby5l0cfx65dmq2dsk available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `SnsEncryptedKms` | sns-encrypted-kms | `SNS_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/bn8ygh3zsy33drdeojmu09a4z available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `VpcDefaultSecurityGroupClosed` | vpc-default-security-group-closed | `VPC_DEFAULT_SECURITY_GROUP_CLOSED` | Control arn:aws:controlcatalog:::control/3ucly6t3j33t5zhbzy45l619n available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `VpcFlowLogsEnabled` | vpc-flow-logs-enabled | `VPC_FLOW_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/22484xhzccf9twis5gmdt7uic available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `VpcNetworkAclUnusedCheck` | vpc-network-acl-unused-check | `VPC_NETWORK_ACL_UNUSED_CHECK` | Control arn:aws:controlcatalog:::control/byl0p8blpglx6cd6p6uns54dh available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `VpcSgOpenOnlyToAuthorizedPorts` | vpc-sg-open-only-to-authorized-ports | `VPC_SG_OPEN_ONLY_TO_AUTHORIZED_PORTS` | Control arn:aws:controlcatalog:::control/csnvrw7mgr6rhsxaubf2tjvor available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `VpcVpn2TunnelsUp` | vpc-vpn-2-tunnels-up | `VPC_VPN_2_TUNNELS_UP` | Control arn:aws:controlcatalog:::control/60jvqmtgwqtikxb0hf1lt4iuw available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
| `Wafv2LoggingEnabled` | wafv2-logging-enabled | `WAFV2_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/e2295tj5r7h3b8s220ma33bxd available in eu-west-2 per ctrlcat snapshot 2026-12-29. |
