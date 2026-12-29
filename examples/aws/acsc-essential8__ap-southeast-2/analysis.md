# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T05:29:32+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-ACSC-Essential8.yaml`
- **input_sha256**: `229b25fe94d32a8a66b9f2be03e4443dfa9376d1ca6d153b11bfda669d579b40`
- **target_region**: `ap-southeast-2`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-ACSC-Essential8.yaml', 'target': 'ap-southeast-2', 'analysis': 'out/acsc-essential8__ap-southeast-2.md', 'analysis_format': 'both', 'output': 'out/acsc-essential8__ap-southeast-2.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 45 |
| BLOCKED | 0 |
| LIKELY_DEPLOYABLE | 3 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 1 |
| CUSTOM | 0 |
| TOTAL | 49 |

## UNKNOWN (1)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (3)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `IamCustomerPolicyBlockedKmsActions` | iam-customer-policy-blocked-kms-actions | `IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 44 catalog controls available in ap-southeast-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `IamInlinePolicyBlockedKmsActions` | iam-inline-policy-blocked-kms-actions | `IAM_INLINE_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_INLINE_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 44 catalog controls available in ap-southeast-2 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterMaintenancesettingsCheck` | redshift-cluster-maintenancesettings-check | `REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 37 catalog controls available in ap-southeast-2 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (45)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AlbWafEnabled` | alb-waf-enabled | `ALB_WAF_ENABLED` | Control arn:aws:controlcatalog:::control/cbjkljv39xm9pnuitpntsm4xd available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ApiGwAssociatedWithWaf` | api-gw-associated-with-waf | `API_GW_ASSOCIATED_WITH_WAF` | Control arn:aws:controlcatalog:::control/6v5h4r1o0qmazty6uy4v641rg available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `AuroraResourcesProtectedByBackupPlan` | aurora-resources-protected-by-backup-plan | `AURORA_RESOURCES_PROTECTED_BY_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/5v9l25gsxucfgiowfbp5ixh7y available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `BackupPlanMinFrequencyAndMinRetentionCheck` | backup-plan-min-frequency-and-min-retention-check | `BACKUP_PLAN_MIN_FREQUENCY_AND_MIN_RETENTION_CHECK` | Control arn:aws:controlcatalog:::control/dagreqi0i3fitenunuuo4q64t available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `BackupRecoveryPointManualDeletionDisabled` | backup-recovery-point-manual-deletion-disabled | `BACKUP_RECOVERY_POINT_MANUAL_DELETION_DISABLED` | Control arn:aws:controlcatalog:::control/d1wltz1jx8c4aok5062g4kzz3 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CodebuildProjectEnvironmentPrivilegedCheck` | codebuild-project-environment-privileged-check | `CODEBUILD_PROJECT_ENVIRONMENT_PRIVILEGED_CHECK` | Control arn:aws:controlcatalog:::control/b2ld0ruiijt1kgj7t8eom6xxm available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `DbInstanceBackupEnabled` | db-instance-backup-enabled | `DB_INSTANCE_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/898hwfqbuq680d6e3gpzwilht available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `DynamodbInBackupPlan` | dynamodb-in-backup-plan | `DYNAMODB_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dm91qhaj7bjtyrovbq0szj49u available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `EbsInBackupPlan` | ebs-in-backup-plan | `EBS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/129gcq7rggc9ej3wpxym6renr available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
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
| `EfsInBackupPlan` | efs-in-backup-plan | `EFS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/d7tno6cknpf28fwxv732m7kou available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticBeanstalkManagedUpdatesEnabled` | elastic-beanstalk-managed-updates-enabled | `ELASTIC_BEANSTALK_MANAGED_UPDATES_ENABLED` | Control arn:aws:controlcatalog:::control/c6t4ikrmm22akjz243rjar3zf available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `ElasticacheRedisClusterAutomaticBackupCheck` | elasticache-redis-cluster-automatic-backup-check | `ELASTICACHE_REDIS_CLUSTER_AUTOMATIC_BACKUP_CHECK` | Control arn:aws:controlcatalog:::control/b49lm4qbixknybu7iouqvk06e available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamNoInlinePolicyCheck` | iam-no-inline-policy-check | `IAM_NO_INLINE_POLICY_CHECK` | Control arn:aws:controlcatalog:::control/bi738zni6ovf9d6dagobqtk6g available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithAdminAccess` | iam-policy-no-statements-with-admin-access | `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` | Control arn:aws:controlcatalog:::control/byrg7iwyl4azhecyhqtq8ocw1 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithFullAccess` | iam-policy-no-statements-with-full-access | `IAM_POLICY_NO_STATEMENTS_WITH_FULL_ACCESS` | Control arn:aws:controlcatalog:::control/1y2qzm1bd1pnickalkqh0613s available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserGroupMembershipCheck` | iam-user-group-membership-check | `IAM_USER_GROUP_MEMBERSHIP_CHECK` | Control arn:aws:controlcatalog:::control/36e8sbe5pvii5djj6ladnb4kj available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `IamUserMfaEnabled` | iam-user-mfa-enabled | `IAM_USER_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/7z1uzm6s8qk7ym7m0sm56cq0u available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `MfaEnabledForIamConsoleAccess` | mfa-enabled-for-iam-console-access | `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS` | Control arn:aws:controlcatalog:::control/1fvktjhpo9wdpt3pjb2wsz7nt available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsAutomaticMinorVersionUpgradeEnabled` | rds-automatic-minor-version-upgrade-enabled | `RDS_AUTOMATIC_MINOR_VERSION_UPGRADE_ENABLED` | Control arn:aws:controlcatalog:::control/6ws6s5qbu95djrng4qa5kvdtx available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInBackupPlan` | rds-in-backup-plan | `RDS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/65zs7yhokrozr3ejpr072fj2r available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RdsInstanceIamAuthenticationEnabled` | rds-instance-iam-authentication-enabled | `RDS_INSTANCE_IAM_AUTHENTICATION_ENABLED` | Control arn:aws:controlcatalog:::control/79pdo9ibh5vu7zjv87yymetc3 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RedshiftBackupEnabled` | redshift-backup-enabled | `REDSHIFT_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/5raetjvvorzp8ch7z179frg7i available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RootAccountHardwareMfaEnabled` | root-account-hardware-mfa-enabled | `ROOT_ACCOUNT_HARDWARE_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/227ph3vim64tdwv5mfagjd22r available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `RootAccountMfaEnabled` | root-account-mfa-enabled | `ROOT_ACCOUNT_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/24izmu4k16gv9tvd7sexnyrfy available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketReplicationEnabled` | s3-bucket-replication-enabled | `S3_BUCKET_REPLICATION_ENABLED` | Control arn:aws:controlcatalog:::control/1b5pd15ptedn8ojscxjla3dsc available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketVersioningEnabled` | s3-bucket-versioning-enabled | `S3_BUCKET_VERSIONING_ENABLED` | Control arn:aws:controlcatalog:::control/e7pjiyz7qwijz4hvngvnsa61g available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalRuleNotEmpty` | waf-regional-rule-not-empty | `WAF_REGIONAL_RULE_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/7c7tc9pzwk0lwdy8uk8u3f2nw available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalRulegroupNotEmpty` | waf-regional-rulegroup-not-empty | `WAF_REGIONAL_RULEGROUP_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/33ix93zlvcyz8b6xjizbmak94 available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalWebaclNotEmpty` | waf-regional-webacl-not-empty | `WAF_REGIONAL_WEBACL_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/88otqyypf6r0bj8g2tk4ysv5a available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `CloudwatchLogGroupEncrypted` | cloudwatch-log-group-encrypted | `CLOUDWATCH_LOG_GROUP_ENCRYPTED` | Control arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrdo7mej available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceLaunchedWithAllowedAmi` | ec2-instance-launched-with-allowed-ami | `EC2_INSTANCE_LAUNCHED_WITH_ALLOWED_AMI` | Control arn:aws:controlcatalog:::control/ay2yhkdhtwzgian0vrtd0g7no available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
| `S3BucketDefaultLockEnabled` | s3-bucket-default-lock-enabled | `S3_BUCKET_DEFAULT_LOCK_ENABLED` | Control arn:aws:controlcatalog:::control/ekmem2ri1kf0s2ff4gfcdfkyh available in ap-southeast-2 per ctrlcat snapshot 2026-12-29. |
