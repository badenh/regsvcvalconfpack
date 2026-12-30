# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-30T05:13:56+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-NBC-TRMG.yaml`
- **input_sha256**: `023c0109b9c1f432e076b442f6e6e6d86979350412fa0325f1a0a0a29b692b93`
- **target_region**: `ap-southeast-5`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **data_source**: `local:/tmp/awsctrlcat/data`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-NBC-TRMG.yaml', 'target': 'ap-southeast-5', 'analysis': 'out/nbc-trmg__ap-southeast-5.md', 'analysis_format': 'both', 'output': 'out/nbc-trmg__ap-southeast-5.modified.yaml', 'mutation_mode': 'condition', 'bundle': None, 'snapshot_tag': 'data-latest', 'release_repo': 'badenh/regsvcvalconfpack', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 67 |
| BLOCKED | 53 |
| LIKELY_DEPLOYABLE | 6 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 4 |
| CUSTOM | 0 |
| TOTAL | 130 |

## BLOCKED (53)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AccountPartOfOrganizations` | account-part-of-organizations | `ACCOUNT_PART_OF_ORGANIZATIONS` | Control arn:aws:controlcatalog:::control/4x11tie7h25sws4g7ilakhcb7 not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ApiGwCacheEnabledAndEncrypted` | api-gw-cache-enabled-and-encrypted | `API_GW_CACHE_ENABLED_AND_ENCRYPTED` | Control arn:aws:controlcatalog:::control/8yfgv1as4flg600mdijhjyq69 not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `AutoscalingLaunchConfigPublicIpDisabled` | autoscaling-launch-config-public-ip-disabled | `AUTOSCALING_LAUNCH_CONFIG_PUBLIC_IP_DISABLED` | Control arn:aws:controlcatalog:::control/aemn4s3hxv9erree434pvjboi not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `CloudtrailS3DataeventsEnabled` | cloudtrail-s3-dataevents-enabled | `CLOUDTRAIL_S3_DATAEVENTS_ENABLED` | Control arn:aws:controlcatalog:::control/1m3wi9y66gi199vwyqmu4lm4l not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `CloudwatchLogGroupEncrypted` | cloudwatch-log-group-encrypted | `CLOUDWATCH_LOG_GROUP_ENCRYPTED` | Control arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrdo7mej not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `DmsReplicationNotPublic` | dms-replication-not-public | `DMS_REPLICATION_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dekrrxbiux86m6jdowdsbamze not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `DynamodbInBackupPlan` | dynamodb-in-backup-plan | `DYNAMODB_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/dm91qhaj7bjtyrovbq0szj49u not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `DynamodbTableEncryptedKms` | dynamodb-table-encrypted-kms | `DYNAMODB_TABLE_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/a0ufrfbomg90qbskltuop262u not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `DynamodbThroughputLimitCheck` | dynamodb-throughput-limit-check | `DYNAMODB_THROUGHPUT_LIMIT_CHECK` | Control arn:aws:controlcatalog:::control/e962xnnuz3i5h3018afnpet2c not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EbsInBackupPlan` | ebs-in-backup-plan | `EBS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/129gcq7rggc9ej3wpxym6renr not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EbsOptimizedInstance` | ebs-optimized-instance | `EBS_OPTIMIZED_INSTANCE` | Control arn:aws:controlcatalog:::control/2j9gjxqfo040xtx8kd1jf4ni6 not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceProfileAttached` | ec2-instance-profile-attached | `EC2_INSTANCE_PROFILE_ATTACHED` | Control arn:aws:controlcatalog:::control/f31dtpeonlx0amimdud6i2pmd not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstanceAssociationComplianceStatusCheck` | ec2-managedinstance-association-compliance-status-check | `EC2_MANAGEDINSTANCE_ASSOCIATION_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/23cehjs5sagfqbdqtwk6tf8xd not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstancePatchComplianceStatusCheck` | ec2-managedinstance-patch-compliance-status-check | `EC2_MANAGEDINSTANCE_PATCH_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/9x8bliurtv4otol02qs02pgrf not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElasticacheRedisClusterAutomaticBackupCheck` | elasticache-redis-cluster-automatic-backup-check | `ELASTICACHE_REDIS_CLUSTER_AUTOMATIC_BACKUP_CHECK` | Control arn:aws:controlcatalog:::control/b49lm4qbixknybu7iouqvk06e not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchInVpcOnly` | elasticsearch-in-vpc-only | `ELASTICSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/2civrte1w8tqff4vbtzdl4abq not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `Elbv2AcmCertificateRequired` | elbv2-acm-certificate-required | `ELBV2_ACM_CERTIFICATE_REQUIRED` | Control arn:aws:controlcatalog:::control/aazzef7lptl5umta6690p6u5c not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EmrKerberosEnabled` | emr-kerberos-enabled | `EMR_KERBEROS_ENABLED` | Control arn:aws:controlcatalog:::control/4cunuftsudepk2g3243rpctmc not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EmrMasterNoPublicIp` | emr-master-no-public-ip | `EMR_MASTER_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/5cnql6so7p7bs0khdjodjr9e2 not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyNonArchivedFindings` | guardduty-non-archived-findings | `GUARDDUTY_NON_ARCHIVED_FINDINGS` | Control arn:aws:controlcatalog:::control/dapfipucxch2ujdmluzeiunbb not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamGroupHasUsersCheck` | iam-group-has-users-check | `IAM_GROUP_HAS_USERS_CHECK` | Control arn:aws:controlcatalog:::control/3jw8po9x95lr2nob65iaqhqir not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamNoInlinePolicyCheck` | iam-no-inline-policy-check | `IAM_NO_INLINE_POLICY_CHECK` | Control arn:aws:controlcatalog:::control/bi738zni6ovf9d6dagobqtk6g not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamPasswordPolicy` | iam-password-policy | `IAM_PASSWORD_POLICY` | Control arn:aws:controlcatalog:::control/dmb52g7tw004w9iede1pgb1fj not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithAdminAccess` | iam-policy-no-statements-with-admin-access | `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` | Control arn:aws:controlcatalog:::control/byrg7iwyl4azhecyhqtq8ocw1 not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithFullAccess` | iam-policy-no-statements-with-full-access | `IAM_POLICY_NO_STATEMENTS_WITH_FULL_ACCESS` | Control arn:aws:controlcatalog:::control/1y2qzm1bd1pnickalkqh0613s not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamUserGroupMembershipCheck` | iam-user-group-membership-check | `IAM_USER_GROUP_MEMBERSHIP_CHECK` | Control arn:aws:controlcatalog:::control/36e8sbe5pvii5djj6ladnb4kj not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamUserMfaEnabled` | iam-user-mfa-enabled | `IAM_USER_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/7z1uzm6s8qk7ym7m0sm56cq0u not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IamUserNoPoliciesCheck` | iam-user-no-policies-check | `IAM_USER_NO_POLICIES_CHECK` | Control arn:aws:controlcatalog:::control/edlyctp7fji2loww5ndk0ym5w not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `InternetGatewayAuthorizedVpcOnly` | internet-gateway-authorized-vpc-only | `INTERNET_GATEWAY_AUTHORIZED_VPC_ONLY` | Control arn:aws:controlcatalog:::control/1d908j9c0qtyr5vq7mora1ht2 not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `KmsCmkNotScheduledForDeletion` | kms-cmk-not-scheduled-for-deletion | `KMS_CMK_NOT_SCHEDULED_FOR_DELETION` | Control arn:aws:controlcatalog:::control/4kbh6euysu0ufxhdzh76kq6rd not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `LambdaConcurrencyCheck` | lambda-concurrency-check | `LAMBDA_CONCURRENCY_CHECK` | Control arn:aws:controlcatalog:::control/a8kv9idlfwwes0ms50f5nv3vv not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `LambdaDlqCheck` | lambda-dlq-check | `LAMBDA_DLQ_CHECK` | Control arn:aws:controlcatalog:::control/dkpf1f6xw11dvtzzhrt1aa1cs not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `MfaEnabledForIamConsoleAccess` | mfa-enabled-for-iam-console-access | `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS` | Control arn:aws:controlcatalog:::control/1fvktjhpo9wdpt3pjb2wsz7nt not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `NoUnrestrictedRouteToIgw` | no-unrestricted-route-to-igw | `NO_UNRESTRICTED_ROUTE_TO_IGW` | Control arn:aws:controlcatalog:::control/b8pjfqosgkgknznstduvel4rh not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `OpensearchAuditLoggingEnabled` | opensearch-audit-logging-enabled | `OPENSEARCH_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3elcownqqfvlxp08rlz4r8fj not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `OpensearchEncryptedAtRest` | opensearch-encrypted-at-rest | `OPENSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/70u9gks728rcr33237rckvzbo not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `OpensearchInVpcOnly` | opensearch-in-vpc-only | `OPENSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/eii6ethb01dgch5ruy0ycag5g not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `OpensearchLogsToCloudwatch` | opensearch-logs-to-cloudwatch | `OPENSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/busl8v9ammpova2fu55ho38xr not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `OpensearchNodeToNodeEncryptionCheck` | opensearch-node-to-node-encryption-check | `OPENSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/6zhndmw4dunmhrc0kgb7hbs4q not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsInBackupPlan` | rds-in-backup-plan | `RDS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/65zs7yhokrozr3ejpr072fj2r not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RedshiftAuditLoggingEnabled` | redshift-audit-logging-enabled | `REDSHIFT_AUDIT_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/adj33e6m5rftzqprcwpkyp5op not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RedshiftBackupEnabled` | redshift-backup-enabled | `REDSHIFT_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/5raetjvvorzp8ch7z179frg7i not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RedshiftClusterPublicAccessCheck` | redshift-cluster-public-access-check | `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/1oxkwnc4hwhi2ndv6ekwy7np7 not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RootAccountHardwareMfaEnabled` | root-account-hardware-mfa-enabled | `ROOT_ACCOUNT_HARDWARE_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/227ph3vim64tdwv5mfagjd22r not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RootAccountMfaEnabled` | root-account-mfa-enabled | `ROOT_ACCOUNT_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/24izmu4k16gv9tvd7sexnyrfy not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `SagemakerEndpointConfigurationKmsKeyConfigured` | sagemaker-endpoint-configuration-kms-key-configured | `SAGEMAKER_ENDPOINT_CONFIGURATION_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/i4cdcl01auws2k0z9x9nt0ka not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookInstanceKmsKeyConfigured` | sagemaker-notebook-instance-kms-key-configured | `SAGEMAKER_NOTEBOOK_INSTANCE_KMS_KEY_CONFIGURED` | Control arn:aws:controlcatalog:::control/3b7ib9mi87kcw90atgx2nboax not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookNoDirectInternetAccess` | sagemaker-notebook-no-direct-internet-access | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS` | Control arn:aws:controlcatalog:::control/66gfl06uj1v999z53szvu0exa not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `SecretsmanagerUsingCmk` | secretsmanager-using-cmk | `SECRETSMANAGER_USING_CMK` | Control arn:aws:controlcatalog:::control/cvyb00yl82opa9octif63s9b1 not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `SecurityhubEnabled` | securityhub-enabled | `SECURITYHUB_ENABLED` | Control arn:aws:controlcatalog:::control/1klk5z4sby5l0cfx65dmq2dsk not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `SsmDocumentNotPublic` | ssm-document-not-public | `SSM_DOCUMENT_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dfanrd8y5p7oj8fjyugqnakfr not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `Wafv2LoggingEnabled` | wafv2-logging-enabled | `WAFV2_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/e2295tj5r7h3b8s220ma33bxd not available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |

## UNKNOWN (4)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AccessKeysRotated` | access-keys-rotated | `ACCESS_KEYS_ROTATED` | SourceIdentifier 'ACCESS_KEYS_ROTATED' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `VulnMitigatedAccepted` | vuln-mitigated-accepted | `AWS_CONFIG_PROCESS_CHECK` | SourceIdentifier 'AWS_CONFIG_PROCESS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `SecurityAwarenessProgramExists` | security-awareness-program-exists | `AWS_CONFIG_PROCESS_CHECK` | SourceIdentifier 'AWS_CONFIG_PROCESS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (6)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `CloudwatchAlarmActionCheck` | cloudwatch-alarm-action-check | `CLOUDWATCH_ALARM_ACTION_CHECK` | SourceIdentifier 'CLOUDWATCH_ALARM_ACTION_CHECK' not in Control Catalog; service 'cloudwatch' inferred from scope has 4 catalog controls available in ap-southeast-5 — service is reachable. Verify the specific managed rule availability with AWS. |
| `IamCustomerPolicyBlockedKmsActions` | iam-customer-policy-blocked-kms-actions | `IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 5 catalog controls available in ap-southeast-5 — service is reachable. Verify the specific managed rule availability with AWS. |
| `IamInlinePolicyBlockedKmsActions` | iam-inline-policy-blocked-kms-actions | `IAM_INLINE_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_INLINE_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 5 catalog controls available in ap-southeast-5 — service is reachable. Verify the specific managed rule availability with AWS. |
| `InstancesInVpc` | ec2-instances-in-vpc | `INSTANCES_IN_VPC` | SourceIdentifier 'INSTANCES_IN_VPC' not in Control Catalog; service 'ec2' inferred from scope has 75 catalog controls available in ap-southeast-5 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterConfigurationCheck` | redshift-cluster-configuration-check | `REDSHIFT_CLUSTER_CONFIGURATION_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_CONFIGURATION_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 17 catalog controls available in ap-southeast-5 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterMaintenancesettingsCheck` | redshift-cluster-maintenancesettings-check | `REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 17 catalog controls available in ap-southeast-5 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (67)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AcmCertificateExpirationCheck` | acm-certificate-expiration-check | `ACM_CERTIFICATE_EXPIRATION_CHECK` | Control arn:aws:controlcatalog:::control/a6kwsgw65ayxiqg7dhzbz2n7w available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpDropInvalidHeaderEnabled` | alb-http-drop-invalid-header-enabled | `ALB_HTTP_DROP_INVALID_HEADER_ENABLED` | Control arn:aws:controlcatalog:::control/3zmcr7k70jd9p67y5h1gksa26 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `AlbHttpToHttpsRedirectionCheck` | alb-http-to-https-redirection-check | `ALB_HTTP_TO_HTTPS_REDIRECTION_CHECK` | Control arn:aws:controlcatalog:::control/al4qqb9eufjozqgn8bbxxwg1p available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `AlbWafEnabled` | alb-waf-enabled | `ALB_WAF_ENABLED` | Control arn:aws:controlcatalog:::control/cbjkljv39xm9pnuitpntsm4xd available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ApiGwAssociatedWithWaf` | api-gw-associated-with-waf | `API_GW_ASSOCIATED_WITH_WAF` | Control arn:aws:controlcatalog:::control/6v5h4r1o0qmazty6uy4v641rg available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ApiGwExecutionLoggingEnabled` | api-gw-execution-logging-enabled | `API_GW_EXECUTION_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/aayte0p9vah5rp97z6yfbytl2 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ApiGwSslEnabled` | api-gw-ssl-enabled | `API_GW_SSL_ENABLED` | Control arn:aws:controlcatalog:::control/elhhqhejew66ubuqpf8ankj1n available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `AutoscalingGroupElbHealthcheckRequired` | autoscaling-group-elb-healthcheck-required | `AUTOSCALING_GROUP_ELB_HEALTHCHECK_REQUIRED` | Control arn:aws:controlcatalog:::control/67ddhxlwnbbh3y9b1t63uhq7t available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailCloudWatchLogsEnabled` | cloud-trail-cloud-watch-logs-enabled | `CLOUD_TRAIL_CLOUD_WATCH_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/9vnj728czsv4m6pflfqt21bw2 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailEnabled` | cloudtrail-enabled | `CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/8sdhbqfe2fsmh3b1i2b24xaic available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailEncryptionEnabled` | cloud-trail-encryption-enabled | `CLOUD_TRAIL_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/b5uo2i5cg3b32u00h3fx6fbrt available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `CloudTrailLogFileValidationEnabled` | cloud-trail-log-file-validation-enabled | `CLOUD_TRAIL_LOG_FILE_VALIDATION_ENABLED` | Control arn:aws:controlcatalog:::control/85z4kpyxbo5nepzfwbfwwxjx7 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `CmkBackingKeyRotationEnabled` | cmk-backing-key-rotation-enabled | `CMK_BACKING_KEY_ROTATION_ENABLED` | Control arn:aws:controlcatalog:::control/7305ygy72ra2amwqjl1bqrmrw available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `CwLoggroupRetentionPeriodCheck` | cw-loggroup-retention-period-check | `CW_LOGGROUP_RETENTION_PERIOD_CHECK` | Control arn:aws:controlcatalog:::control/br8f3rbgtez3tn85jjem3nom available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `DbInstanceBackupEnabled` | db-instance-backup-enabled | `DB_INSTANCE_BACKUP_ENABLED` | Control arn:aws:controlcatalog:::control/898hwfqbuq680d6e3gpzwilht available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `DynamodbAutoscalingEnabled` | dynamodb-autoscaling-enabled | `DYNAMODB_AUTOSCALING_ENABLED` | Control arn:aws:controlcatalog:::control/55i15zi1ernedla1x1ymgz3gb available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `DynamodbPitrEnabled` | dynamodb-pitr-enabled | `DYNAMODB_PITR_ENABLED` | Control arn:aws:controlcatalog:::control/84nv76hw5unav96w8dhvnx5pw available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EbsSnapshotPublicRestorableCheck` | ebs-snapshot-public-restorable-check | `EBS_SNAPSHOT_PUBLIC_RESTORABLE_CHECK` | Control arn:aws:controlcatalog:::control/87qo8rsoettjrxjevmjqcw1tu available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `Ec2EbsEncryptionByDefault` | ec2-ebs-encryption-by-default | `EC2_EBS_ENCRYPTION_BY_DEFAULT` | Control arn:aws:controlcatalog:::control/do2podvuuqioqdro24fny7tbf available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceManagedBySsm` | ec2-instance-managed-by-systems-manager | `EC2_INSTANCE_MANAGED_BY_SSM` | Control arn:aws:controlcatalog:::control/4umpryrg5l61yhv1ixcdou0ma available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceNoPublicIp` | ec2-instance-no-public-ip | `EC2_INSTANCE_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/4v7xtm83uvvyulk1wwpm4qm3s available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EcsTaskDefinitionUserForHostModeCheck` | ecs-task-definition-user-for-host-mode-check | `ECS_TASK_DEFINITION_USER_FOR_HOST_MODE_CHECK` | Control arn:aws:controlcatalog:::control/1u5o8koaeizetwh45ww61jvkc available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EfsEncryptedCheck` | efs-encrypted-check | `EFS_ENCRYPTED_CHECK` | Control arn:aws:controlcatalog:::control/8qmzz7l2841u6bvwpkiug38ta available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EfsInBackupPlan` | efs-in-backup-plan | `EFS_IN_BACKUP_PLAN` | Control arn:aws:controlcatalog:::control/d7tno6cknpf28fwxv732m7kou available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElasticBeanstalkManagedUpdatesEnabled` | elastic-beanstalk-managed-updates-enabled | `ELASTIC_BEANSTALK_MANAGED_UPDATES_ENABLED` | Control arn:aws:controlcatalog:::control/c6t4ikrmm22akjz243rjar3zf available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchEncryptedAtRest` | elasticsearch-encrypted-at-rest | `ELASTICSEARCH_ENCRYPTED_AT_REST` | Control arn:aws:controlcatalog:::control/1htmm2mdbikdwrhu5bv79cmlr available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchLogsToCloudwatch` | elasticsearch-logs-to-cloudwatch | `ELASTICSEARCH_LOGS_TO_CLOUDWATCH` | Control arn:aws:controlcatalog:::control/c2ziaexqoadwgu1ag4fy3jiub available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchNodeToNodeEncryptionCheck` | elasticsearch-node-to-node-encryption-check | `ELASTICSEARCH_NODE_TO_NODE_ENCRYPTION_CHECK` | Control arn:aws:controlcatalog:::control/e6hqqjlnxgc60q5iectnqc3r9 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElbAcmCertificateRequired` | elb-acm-certificate-required | `ELB_ACM_CERTIFICATE_REQUIRED` | Control arn:aws:controlcatalog:::control/1e98pqwnhavm1drjqn1sc8mnr available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElbCrossZoneLoadBalancingEnabled` | elb-cross-zone-load-balancing-enabled | `ELB_CROSS_ZONE_LOAD_BALANCING_ENABLED` | Control arn:aws:controlcatalog:::control/5lxgd9myiavljcmdrcwpzssou available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElbDeletionProtectionEnabled` | elb-deletion-protection-enabled | `ELB_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/69gdl4q17ex3graa3g2xjajro available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElbLoggingEnabled` | elb-logging-enabled | `ELB_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/8abhdcvu10syqrdyfgr2300px available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `ElbTlsHttpsListenersOnly` | elb-tls-https-listeners-only | `ELB_TLS_HTTPS_LISTENERS_ONLY` | Control arn:aws:controlcatalog:::control/7laz29268m0wkplaj7z2fxxl available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `EncryptedVolumes` | encrypted-volumes | `ENCRYPTED_VOLUMES` | Control arn:aws:controlcatalog:::control/503uicglhjkokaajywfpt6ros available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyEnabledCentralized` | guardduty-enabled-centralized | `GUARDDUTY_ENABLED_CENTRALIZED` | Control arn:aws:controlcatalog:::control/9xv17a25orapqa36e19o5b8lp available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `IncomingSshDisabled` | restricted-ssh | `INCOMING_SSH_DISABLED` | Control arn:aws:controlcatalog:::control/6rilu41n0gb9w6mxrkyewoer4 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `LambdaFunctionPublicAccessProhibited` | lambda-function-public-access-prohibited | `LAMBDA_FUNCTION_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/b2gzofz99eb7nsuj5g8wcimse available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `LambdaInsideVpc` | lambda-inside-vpc | `LAMBDA_INSIDE_VPC` | Control arn:aws:controlcatalog:::control/jy5yd51dcuq7lndh6tzq1odh available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `MultiRegionCloudTrailEnabled` | multi-region-cloudtrail-enabled | `MULTI_REGION_CLOUD_TRAIL_ENABLED` | Control arn:aws:controlcatalog:::control/d5kdbugbadk3r481vtwnvoynv available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsAutomaticMinorVersionUpgradeEnabled` | rds-automatic-minor-version-upgrade-enabled | `RDS_AUTOMATIC_MINOR_VERSION_UPGRADE_ENABLED` | Control arn:aws:controlcatalog:::control/6ws6s5qbu95djrng4qa5kvdtx available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsInstanceDeletionProtectionEnabled` | rds-instance-deletion-protection-enabled | `RDS_INSTANCE_DELETION_PROTECTION_ENABLED` | Control arn:aws:controlcatalog:::control/dvh6tu4zkh9fhkn7xzek0tr14 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsInstancePublicAccessCheck` | rds-instance-public-access-check | `RDS_INSTANCE_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/4jc77cq1lcr7g64xywwypykv8 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsLoggingEnabled` | rds-logging-enabled | `RDS_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/3a7k1z5o943itc77t9ekmnykr available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsMultiAzSupport` | rds-multi-az-support | `RDS_MULTI_AZ_SUPPORT` | Control arn:aws:controlcatalog:::control/uoq8qmmfrrflt27ud1nb5cc7 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsClusterMultiAzEnabled` | rds-cluster-multi-az-enabled | `RDS_CLUSTER_MULTI_AZ_ENABLED` | Control arn:aws:controlcatalog:::control/4riakbawonwv6y4kfjj1y0lsq available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotEncrypted` | rds-snapshot-encrypted | `RDS_SNAPSHOT_ENCRYPTED` | Control arn:aws:controlcatalog:::control/84hd48gyrb6e5ribkmsoub44c available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotsPublicProhibited` | rds-snapshots-public-prohibited | `RDS_SNAPSHOTS_PUBLIC_PROHIBITED` | Control arn:aws:controlcatalog:::control/1h4eyqyyonp19dlrreqf1i3w0 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RdsStorageEncrypted` | rds-storage-encrypted | `RDS_STORAGE_ENCRYPTED` | Control arn:aws:controlcatalog:::control/e34kieahgkm0lggs5g0s412jt available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RedshiftClusterKmsEnabled` | redshift-cluster-kms-enabled | `REDSHIFT_CLUSTER_KMS_ENABLED` | Control arn:aws:controlcatalog:::control/7a1sn8cow33mgz8w5pp5hoyqr available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RedshiftEnhancedVpcRoutingEnabled` | redshift-enhanced-vpc-routing-enabled | `REDSHIFT_ENHANCED_VPC_ROUTING_ENABLED` | Control arn:aws:controlcatalog:::control/b1xsz5qmfdvv321d2vbjoqhqo available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RedshiftRequireTlsSsl` | redshift-require-tls-ssl | `REDSHIFT_REQUIRE_TLS_SSL` | Control arn:aws:controlcatalog:::control/dfbp3c8jerraflh2g68427p4k available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `RestrictedIncomingTraffic` | restricted-common-ports | `RESTRICTED_INCOMING_TRAFFIC` | Control arn:aws:controlcatalog:::control/df2ta5ytg2zatj1q7y5e09u32 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3AccountLevelPublicAccessBlocksPeriodic` | s3-account-level-public-access-blocks-periodic | `S3_ACCOUNT_LEVEL_PUBLIC_ACCESS_BLOCKS_PERIODIC` | Control arn:aws:controlcatalog:::control/6wmutsohbkwhfw6sf7cbt5e81 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3BucketLoggingEnabled` | s3-bucket-logging-enabled | `S3_BUCKET_LOGGING_ENABLED` | Control arn:aws:controlcatalog:::control/bd9d97ndoue5lss1zjjiecle4 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicReadProhibited` | s3-bucket-public-read-prohibited | `S3_BUCKET_PUBLIC_READ_PROHIBITED` | Control arn:aws:controlcatalog:::control/8sw3pbid15t9cbww8d2w2qwgf available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicWriteProhibited` | s3-bucket-public-write-prohibited | `S3_BUCKET_PUBLIC_WRITE_PROHIBITED` | Control arn:aws:controlcatalog:::control/9j9nwxj789d82sypnukhyyowy available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3BucketReplicationEnabled` | s3-bucket-replication-enabled | `S3_BUCKET_REPLICATION_ENABLED` | Control arn:aws:controlcatalog:::control/1b5pd15ptedn8ojscxjla3dsc available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3BucketServerSideEncryptionEnabled` | s3-bucket-server-side-encryption-enabled | `S3_BUCKET_SERVER_SIDE_ENCRYPTION_ENABLED` | Control arn:aws:controlcatalog:::control/d4wgeffz6izrb627c2yb8nq8d available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3BucketSslRequestsOnly` | s3-bucket-ssl-requests-only | `S3_BUCKET_SSL_REQUESTS_ONLY` | Control arn:aws:controlcatalog:::control/e5efjudq0b347dgxn86o8fg2o available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3BucketVersioningEnabled` | s3-bucket-versioning-enabled | `S3_BUCKET_VERSIONING_ENABLED` | Control arn:aws:controlcatalog:::control/e7pjiyz7qwijz4hvngvnsa61g available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `S3DefaultEncryptionKms` | s3-default-encryption-kms | `S3_DEFAULT_ENCRYPTION_KMS` | Control arn:aws:controlcatalog:::control/733aqnvt31s52f1avti1exmx2 available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `SnsEncryptedKms` | sns-encrypted-kms | `SNS_ENCRYPTED_KMS` | Control arn:aws:controlcatalog:::control/bn8ygh3zsy33drdeojmu09a4z available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `SubnetAutoAssignPublicIpDisabled` | subnet-auto-assign-public-ip-disabled | `SUBNET_AUTO_ASSIGN_PUBLIC_IP_DISABLED` | Control arn:aws:controlcatalog:::control/50z1ot237wl8u1lv5ufau6qqo available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `VpcDefaultSecurityGroupClosed` | vpc-default-security-group-closed | `VPC_DEFAULT_SECURITY_GROUP_CLOSED` | Control arn:aws:controlcatalog:::control/3ucly6t3j33t5zhbzy45l619n available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `VpcFlowLogsEnabled` | vpc-flow-logs-enabled | `VPC_FLOW_LOGS_ENABLED` | Control arn:aws:controlcatalog:::control/22484xhzccf9twis5gmdt7uic available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `VpcSgOpenOnlyToAuthorizedPorts` | vpc-sg-open-only-to-authorized-ports | `VPC_SG_OPEN_ONLY_TO_AUTHORIZED_PORTS` | Control arn:aws:controlcatalog:::control/csnvrw7mgr6rhsxaubf2tjvor available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
| `VpcVpn2TunnelsUp` | vpc-vpn-2-tunnels-up | `VPC_VPN_2_TUNNELS_UP` | Control arn:aws:controlcatalog:::control/60jvqmtgwqtikxb0hf1lt4iuw available in ap-southeast-5 per ctrlcat snapshot 2026-12-29. |
