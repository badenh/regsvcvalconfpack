# Conformance Pack Region Deployability Analysis

## Provenance

- **tool**: `regsvcvalconfpack`
- **tool_version**: `0.1.0`
- **run_at_utc**: `2026-12-29T05:29:32+00:00`
- **input**: `/Users/badenh/claudetemp/regsvcvalconfpack/samples/Operational-Best-Practices-for-MAS-Notice-655.yaml`
- **input_sha256**: `38fe942b329713520dbeefb8f88ac168250ada5996322c2cefc4a64fa87007f4`
- **target_region**: `ap-southeast-1`
- **ctrlcat_snapshot_date**: `2026-12-29`
- **ctrlcat_sealed_at**: `2026-12-29T03:29:32+00:00`
- **ctrlcat_source**: `/tmp/awsctrlcat/data/snapshots/2026-12-29`
- **mutation_mode**: `condition`
- **cli_args**: `{'input': 'samples/Operational-Best-Practices-for-MAS-Notice-655.yaml', 'target': 'ap-southeast-1', 'analysis': 'out/mas-notice-655__ap-southeast-1.md', 'analysis_format': 'both', 'output': 'out/mas-notice-655__ap-southeast-1.modified.yaml', 'mutation_mode': 'condition', 'ctrlcat_snapshot': '/tmp/awsctrlcat/data', 'builder_rules': '/tmp/awsconfpackrulelens-builder', 'no_fallback': False}`

## Summary

| Verdict | Count |
|---|---:|
| DEPLOYABLE | 60 |
| BLOCKED | 0 |
| LIKELY_DEPLOYABLE | 6 |
| LIKELY_BLOCKED | 0 |
| UNKNOWN | 2 |
| CUSTOM | 0 |
| TOTAL | 68 |

## UNKNOWN (2)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AccessKeysRotated` | access-keys-rotated | `ACCESS_KEYS_ROTATED` | SourceIdentifier 'ACCESS_KEYS_ROTATED' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |
| `IamUserUnusedCredentialsCheck` | iam-user-unused-credentials-check | `IAM_USER_UNUSED_CREDENTIALS_CHECK` | SourceIdentifier 'IAM_USER_UNUSED_CREDENTIALS_CHECK' not in Control Catalog and no scope mapping available in builder rules.json. Verify manually. |

## LIKELY_DEPLOYABLE (6)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `IamCustomerPolicyBlockedKmsActions` | iam-customer-policy-blocked-kms-actions | `IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_CUSTOMER_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 44 catalog controls available in ap-southeast-1 — service is reachable. Verify the specific managed rule availability with AWS. |
| `IamInlinePolicyBlockedKmsActions` | iam-inline-policy-blocked-kms-actions | `IAM_INLINE_POLICY_BLOCKED_KMS_ACTIONS` | SourceIdentifier 'IAM_INLINE_POLICY_BLOCKED_KMS_ACTIONS' not in Control Catalog; service 'iam' inferred from scope has 44 catalog controls available in ap-southeast-1 — service is reachable. Verify the specific managed rule availability with AWS. |
| `InstancesInVpc` | ec2-instances-in-vpc | `INSTANCES_IN_VPC` | SourceIdentifier 'INSTANCES_IN_VPC' not in Control Catalog; service 'ec2' inferred from scope has 155 catalog controls available in ap-southeast-1 — service is reachable. Verify the specific managed rule availability with AWS. |
| `NetfwPolicyDefaultActionFragmentPackets` | netfw-policy-default-action-fragment-packets | `NETFW_POLICY_DEFAULT_ACTION_FRAGMENT_PACKETS` | SourceIdentifier 'NETFW_POLICY_DEFAULT_ACTION_FRAGMENT_PACKETS' not in Control Catalog; service 'networkfirewall' inferred from scope has 21 catalog controls available in ap-southeast-1 — service is reachable. Verify the specific managed rule availability with AWS. |
| `NetfwPolicyDefaultActionFullPackets` | netfw-policy-default-action-full-packets | `NETFW_POLICY_DEFAULT_ACTION_FULL_PACKETS` | SourceIdentifier 'NETFW_POLICY_DEFAULT_ACTION_FULL_PACKETS' not in Control Catalog; service 'networkfirewall' inferred from scope has 21 catalog controls available in ap-southeast-1 — service is reachable. Verify the specific managed rule availability with AWS. |
| `RedshiftClusterMaintenancesettingsCheck` | redshift-cluster-maintenancesettings-check | `REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK` | SourceIdentifier 'REDSHIFT_CLUSTER_MAINTENANCESETTINGS_CHECK' not in Control Catalog; service 'redshift' inferred from scope has 37 catalog controls available in ap-southeast-1 — service is reachable. Verify the specific managed rule availability with AWS. |

## DEPLOYABLE (60)

| Logical ID | Config Rule | SourceIdentifier | Reason |
|---|---|---|---|
| `AccountPartOfOrganizations` | account-part-of-organizations | `ACCOUNT_PART_OF_ORGANIZATIONS` | Control arn:aws:controlcatalog:::control/4x11tie7h25sws4g7ilakhcb7 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `AlbWafEnabled` | alb-waf-enabled | `ALB_WAF_ENABLED` | Control arn:aws:controlcatalog:::control/cbjkljv39xm9pnuitpntsm4xd available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `ApiGwAssociatedWithWaf` | api-gw-associated-with-waf | `API_GW_ASSOCIATED_WITH_WAF` | Control arn:aws:controlcatalog:::control/6v5h4r1o0qmazty6uy4v641rg available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `AutoscalingLaunchConfigPublicIpDisabled` | autoscaling-launch-config-public-ip-disabled | `AUTOSCALING_LAUNCH_CONFIG_PUBLIC_IP_DISABLED` | Control arn:aws:controlcatalog:::control/aemn4s3hxv9erree434pvjboi available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `DmsReplicationNotPublic` | dms-replication-not-public | `DMS_REPLICATION_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dekrrxbiux86m6jdowdsbamze available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `EbsSnapshotPublicRestorableCheck` | ebs-snapshot-public-restorable-check | `EBS_SNAPSHOT_PUBLIC_RESTORABLE_CHECK` | Control arn:aws:controlcatalog:::control/87qo8rsoettjrxjevmjqcw1tu available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `Ec2Imdsv2Check` | ec2-imdsv2-check | `EC2_IMDSV2_CHECK` | Control arn:aws:controlcatalog:::control/3ki3k37g4wid1qy6ztmyk8t8e available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceManagedBySsm` | ec2-instance-managed-by-systems-manager | `EC2_INSTANCE_MANAGED_BY_SSM` | Control arn:aws:controlcatalog:::control/4umpryrg5l61yhv1ixcdou0ma available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceNoPublicIp` | ec2-instance-no-public-ip | `EC2_INSTANCE_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/4v7xtm83uvvyulk1wwpm4qm3s available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `Ec2InstanceProfileAttached` | ec2-instance-profile-attached | `EC2_INSTANCE_PROFILE_ATTACHED` | Control arn:aws:controlcatalog:::control/f31dtpeonlx0amimdud6i2pmd available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstanceAssociationComplianceStatusCheck` | ec2-managedinstance-association-compliance-status-check | `EC2_MANAGEDINSTANCE_ASSOCIATION_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/23cehjs5sagfqbdqtwk6tf8xd available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `Ec2ManagedinstancePatchComplianceStatusCheck` | ec2-managedinstance-patch-compliance-status-check | `EC2_MANAGEDINSTANCE_PATCH_COMPLIANCE_STATUS_CHECK` | Control arn:aws:controlcatalog:::control/9x8bliurtv4otol02qs02pgrf available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `Ec2SecurityGroupAttachedToEniPeriodic` | ec2-security-group-attached-to-eni-periodic | `EC2_SECURITY_GROUP_ATTACHED_TO_ENI_PERIODIC` | Control arn:aws:controlcatalog:::control/3uodvflcgudotpmen8m6gpg9w available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `EcrPrivateImageScanningEnabled` | ecr-private-image-scanning-enabled | `ECR_PRIVATE_IMAGE_SCANNING_ENABLED` | Control arn:aws:controlcatalog:::control/epy9khfb45x57ip53icl2uips available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `ElasticBeanstalkManagedUpdatesEnabled` | elastic-beanstalk-managed-updates-enabled | `ELASTIC_BEANSTALK_MANAGED_UPDATES_ENABLED` | Control arn:aws:controlcatalog:::control/c6t4ikrmm22akjz243rjar3zf available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `ElasticsearchInVpcOnly` | elasticsearch-in-vpc-only | `ELASTICSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/2civrte1w8tqff4vbtzdl4abq available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `EmrKerberosEnabled` | emr-kerberos-enabled | `EMR_KERBEROS_ENABLED` | Control arn:aws:controlcatalog:::control/4cunuftsudepk2g3243rpctmc available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `EmrMasterNoPublicIp` | emr-master-no-public-ip | `EMR_MASTER_NO_PUBLIC_IP` | Control arn:aws:controlcatalog:::control/5cnql6so7p7bs0khdjodjr9e2 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `GuarddutyEnabledCentralized` | guardduty-enabled-centralized | `GUARDDUTY_ENABLED_CENTRALIZED` | Control arn:aws:controlcatalog:::control/9xv17a25orapqa36e19o5b8lp available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamGroupHasUsersCheck` | iam-group-has-users-check | `IAM_GROUP_HAS_USERS_CHECK` | Control arn:aws:controlcatalog:::control/3jw8po9x95lr2nob65iaqhqir available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamNoInlinePolicyCheck` | iam-no-inline-policy-check | `IAM_NO_INLINE_POLICY_CHECK` | Control arn:aws:controlcatalog:::control/bi738zni6ovf9d6dagobqtk6g available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamPasswordPolicy` | iam-password-policy | `IAM_PASSWORD_POLICY` | Control arn:aws:controlcatalog:::control/dmb52g7tw004w9iede1pgb1fj available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithAdminAccess` | iam-policy-no-statements-with-admin-access | `IAM_POLICY_NO_STATEMENTS_WITH_ADMIN_ACCESS` | Control arn:aws:controlcatalog:::control/byrg7iwyl4azhecyhqtq8ocw1 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamPolicyNoStatementsWithFullAccess` | iam-policy-no-statements-with-full-access | `IAM_POLICY_NO_STATEMENTS_WITH_FULL_ACCESS` | Control arn:aws:controlcatalog:::control/1y2qzm1bd1pnickalkqh0613s available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamRootAccessKeyCheck` | iam-root-access-key-check | `IAM_ROOT_ACCESS_KEY_CHECK` | Control arn:aws:controlcatalog:::control/9utgo6tl86bg3e9jaq073vmqw available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamUserGroupMembershipCheck` | iam-user-group-membership-check | `IAM_USER_GROUP_MEMBERSHIP_CHECK` | Control arn:aws:controlcatalog:::control/36e8sbe5pvii5djj6ladnb4kj available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamUserMfaEnabled` | iam-user-mfa-enabled | `IAM_USER_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/7z1uzm6s8qk7ym7m0sm56cq0u available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IamUserNoPoliciesCheck` | iam-user-no-policies-check | `IAM_USER_NO_POLICIES_CHECK` | Control arn:aws:controlcatalog:::control/edlyctp7fji2loww5ndk0ym5w available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `IncomingSshDisabled` | restricted-ssh | `INCOMING_SSH_DISABLED` | Control arn:aws:controlcatalog:::control/6rilu41n0gb9w6mxrkyewoer4 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `InternetGatewayAuthorizedVpcOnly` | internet-gateway-authorized-vpc-only | `INTERNET_GATEWAY_AUTHORIZED_VPC_ONLY` | Control arn:aws:controlcatalog:::control/1d908j9c0qtyr5vq7mora1ht2 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `LambdaFunctionPublicAccessProhibited` | lambda-function-public-access-prohibited | `LAMBDA_FUNCTION_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/b2gzofz99eb7nsuj5g8wcimse available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `LambdaInsideVpc` | lambda-inside-vpc | `LAMBDA_INSIDE_VPC` | Control arn:aws:controlcatalog:::control/jy5yd51dcuq7lndh6tzq1odh available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `MfaEnabledForIamConsoleAccess` | mfa-enabled-for-iam-console-access | `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS` | Control arn:aws:controlcatalog:::control/1fvktjhpo9wdpt3pjb2wsz7nt available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `NetfwPolicyRuleGroupAssociated` | netfw-policy-rule-group-associated | `NETFW_POLICY_RULE_GROUP_ASSOCIATED` | Control arn:aws:controlcatalog:::control/6iakdncc3ecx7fhtxjsxr8lnu available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `NetfwStatelessRuleGroupNotEmpty` | netfw-stateless-rule-group-not-empty | `NETFW_STATELESS_RULE_GROUP_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/8e1qt84tj272gqfztgegncwux available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `NoUnrestrictedRouteToIgw` | no-unrestricted-route-to-igw | `NO_UNRESTRICTED_ROUTE_TO_IGW` | Control arn:aws:controlcatalog:::control/b8pjfqosgkgknznstduvel4rh available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `OpensearchInVpcOnly` | opensearch-in-vpc-only | `OPENSEARCH_IN_VPC_ONLY` | Control arn:aws:controlcatalog:::control/eii6ethb01dgch5ruy0ycag5g available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `RdsAutomaticMinorVersionUpgradeEnabled` | rds-automatic-minor-version-upgrade-enabled | `RDS_AUTOMATIC_MINOR_VERSION_UPGRADE_ENABLED` | Control arn:aws:controlcatalog:::control/6ws6s5qbu95djrng4qa5kvdtx available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `RdsInstancePublicAccessCheck` | rds-instance-public-access-check | `RDS_INSTANCE_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/4jc77cq1lcr7g64xywwypykv8 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `RdsSnapshotsPublicProhibited` | rds-snapshots-public-prohibited | `RDS_SNAPSHOTS_PUBLIC_PROHIBITED` | Control arn:aws:controlcatalog:::control/1h4eyqyyonp19dlrreqf1i3w0 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `RedshiftClusterPublicAccessCheck` | redshift-cluster-public-access-check | `REDSHIFT_CLUSTER_PUBLIC_ACCESS_CHECK` | Control arn:aws:controlcatalog:::control/1oxkwnc4hwhi2ndv6ekwy7np7 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `RedshiftEnhancedVpcRoutingEnabled` | redshift-enhanced-vpc-routing-enabled | `REDSHIFT_ENHANCED_VPC_ROUTING_ENABLED` | Control arn:aws:controlcatalog:::control/b1xsz5qmfdvv321d2vbjoqhqo available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `RestrictedIncomingTraffic` | restricted-common-ports | `RESTRICTED_INCOMING_TRAFFIC` | Control arn:aws:controlcatalog:::control/df2ta5ytg2zatj1q7y5e09u32 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `RootAccountHardwareMfaEnabled` | root-account-hardware-mfa-enabled | `ROOT_ACCOUNT_HARDWARE_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/227ph3vim64tdwv5mfagjd22r available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `RootAccountMfaEnabled` | root-account-mfa-enabled | `ROOT_ACCOUNT_MFA_ENABLED` | Control arn:aws:controlcatalog:::control/24izmu4k16gv9tvd7sexnyrfy available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `S3AccountLevelPublicAccessBlocksPeriodic` | s3-account-level-public-access-blocks-periodic | `S3_ACCOUNT_LEVEL_PUBLIC_ACCESS_BLOCKS_PERIODIC` | Control arn:aws:controlcatalog:::control/6wmutsohbkwhfw6sf7cbt5e81 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `S3BucketLevelPublicAccessProhibited` | s3-bucket-level-public-access-prohibited | `S3_BUCKET_LEVEL_PUBLIC_ACCESS_PROHIBITED` | Control arn:aws:controlcatalog:::control/2i4ram4ies12xq8qqfu4sj959 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicReadProhibited` | s3-bucket-public-read-prohibited | `S3_BUCKET_PUBLIC_READ_PROHIBITED` | Control arn:aws:controlcatalog:::control/8sw3pbid15t9cbww8d2w2qwgf available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `S3BucketPublicWriteProhibited` | s3-bucket-public-write-prohibited | `S3_BUCKET_PUBLIC_WRITE_PROHIBITED` | Control arn:aws:controlcatalog:::control/9j9nwxj789d82sypnukhyyowy available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `SagemakerNotebookNoDirectInternetAccess` | sagemaker-notebook-no-direct-internet-access | `SAGEMAKER_NOTEBOOK_NO_DIRECT_INTERNET_ACCESS` | Control arn:aws:controlcatalog:::control/66gfl06uj1v999z53szvu0exa available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `SecretsmanagerRotationEnabledCheck` | secretsmanager-rotation-enabled-check | `SECRETSMANAGER_ROTATION_ENABLED_CHECK` | Control arn:aws:controlcatalog:::control/4tf01viblttjxqhu35yz90vw1 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `SecretsmanagerScheduledRotationSuccessCheck` | secretsmanager-scheduled-rotation-success-check | `SECRETSMANAGER_SCHEDULED_ROTATION_SUCCESS_CHECK` | Control arn:aws:controlcatalog:::control/4o0knzleua6blz3tcsdsp07f9 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `SecurityhubEnabled` | securityhub-enabled | `SECURITYHUB_ENABLED` | Control arn:aws:controlcatalog:::control/1klk5z4sby5l0cfx65dmq2dsk available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `SsmDocumentNotPublic` | ssm-document-not-public | `SSM_DOCUMENT_NOT_PUBLIC` | Control arn:aws:controlcatalog:::control/dfanrd8y5p7oj8fjyugqnakfr available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `SubnetAutoAssignPublicIpDisabled` | subnet-auto-assign-public-ip-disabled | `SUBNET_AUTO_ASSIGN_PUBLIC_IP_DISABLED` | Control arn:aws:controlcatalog:::control/50z1ot237wl8u1lv5ufau6qqo available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `VpcDefaultSecurityGroupClosed` | vpc-default-security-group-closed | `VPC_DEFAULT_SECURITY_GROUP_CLOSED` | Control arn:aws:controlcatalog:::control/3ucly6t3j33t5zhbzy45l619n available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `VpcSgOpenOnlyToAuthorizedPorts` | vpc-sg-open-only-to-authorized-ports | `VPC_SG_OPEN_ONLY_TO_AUTHORIZED_PORTS` | Control arn:aws:controlcatalog:::control/csnvrw7mgr6rhsxaubf2tjvor available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalRuleNotEmpty` | waf-regional-rule-not-empty | `WAF_REGIONAL_RULE_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/7c7tc9pzwk0lwdy8uk8u3f2nw available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalRulegroupNotEmpty` | waf-regional-rulegroup-not-empty | `WAF_REGIONAL_RULEGROUP_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/33ix93zlvcyz8b6xjizbmak94 available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
| `WafRegionalWebaclNotEmpty` | waf-regional-webacl-not-empty | `WAF_REGIONAL_WEBACL_NOT_EMPTY` | Control arn:aws:controlcatalog:::control/88otqyypf6r0bj8g2tk4ysv5a available in ap-southeast-1 per ctrlcat snapshot 2026-12-29. |
