# Setting Up Isengard with AWS IAM Role

This guide explains how to set up the necessary AWS IAM role for GitLab CI/CD integration using the provided CloudFormation template.

## Prerequisites

- AWS CLI installed and configured with appropriate permissions
- Access to an AWS account where you can create IAM roles
- Isengard access to the AWS account

## Setup Instructions

1. **Deploy the CloudFormation Template**

   The repository includes a CloudFormation template (`aws-credential-vendor-cft.yaml`) that creates the necessary IAM role for GitLab integration.

   ```bash
   aws cloudformation deploy \
     --template-file aws-credential-vendor-cft.yaml \
     --stack-name gitlab-iam-role \
     --capabilities CAPABILITY_NAMED_IAM
   ```

2. **Verify Role Creation**

   After deployment, verify that the role was created successfully:

   ```bash
   aws iam get-role --role-name GitLab
   ```

3. **Update GitLab CI/CD Configuration**

   Update the `AWS_CREDS_TARGET_ROLE` variable in your `.gitlab-ci.yml` file with the ARN of the newly created role:

   ```yaml
   variables:
     AWS_CREDS_TARGET_ROLE: arn:aws:iam::<YOUR_ACCOUNT_ID>:role/GitLab
   ```

   Replace `<YOUR_ACCOUNT_ID>` with your actual AWS account ID.

## Understanding the Role Configuration

The CloudFormation template (`aws-credential-vendor-cft.yaml`) creates an IAM role with the following properties:

- **Role Name**: GitLab
- **Trust Relationship**: Allows the GitLab runner role (`arn:aws:iam::<YOUR_AWS_ACCOUNT_ID>:role/gitlab-runners-prod`) to assume this role
- **Condition**: Requires the GitLab runner to have the tag `GitLab:Group` with value `lex`
- **Permissions**: Grants permissions for:
  - S3 (all actions)
  - SSM Parameter Store (GetParameter)
  - CloudFormation (all actions)
  - IAM PassRole
  - Amazon Lex (all actions)

## Security Considerations

- The role grants broad permissions to several AWS services. Consider restricting these permissions further based on your specific needs.
- The trust relationship is configured to only allow GitLab runners with specific tags to assume the role.

## Troubleshooting

If you encounter issues with the role:

1. Check that the role was created correctly in the IAM console
2. Verify that the trust relationship is configured correctly
3. Ensure that the GitLab runner has the required tags
4. Check CloudTrail logs for any permission-related errors

For more information on AWS IAM roles and trust relationships, see the [AWS IAM documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html).