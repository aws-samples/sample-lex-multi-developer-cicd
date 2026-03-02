## CI/CD Pipeline

### GitLab CI/CD Configuration

The `.gitlab-ci.yml` file in the root of the repository defines our CI/CD pipeline. GitLab specifically looks for this filename to automatically configure and run the pipeline. This file must be named exactly `.gitlab-ci.yml` and must be located in the root directory of your repository.

#### What the Pipeline Does

Our pipeline is configured to:

1. Run automated tests and linting on all branches
2. Deploy ephemeral environments for feature branches and merge requests
3. Deploy to development, staging, and production environments with appropriate approvals
4. Create releases using semantic versioning

#### Key Components

- **Docker Image**: Uses `public.ecr.aws/jsii/superchain:1-bookworm-slim-nightly` for all jobs . This is AWS-provided image that contains tools needed for AWS CDK development, including multiple versions of Node.js, Python, and other dependencies.
- **Stages**: Defines the sequence of operations (testing, deployment, etc.)
- **Environment Variables**: Configures AWS regions, roles, and other settings
- **Jobs**: Defines specific tasks like testing, linting, and deployment
- **Rules**: Controls when jobs run based on branch, tag, or event type

#### Customizing the Pipeline

To customize the CI/CD pipeline for your needs:

1. **Environment Variables**:
   - Set project-specific variables in GitLab (Settings → CI/CD → Variables)
   - Required variable: `CENT_AUTHORIZER_FLAG` (controls centralized authorization)

2. **Deployment Settings**:
   - Modify the CDK deployment commands in the deployment jobs
   - Adjust environment names and configurations as needed

3. **Testing Configuration**:
   - Change the code coverage threshold (currently set to 40%)
   - Add or modify test commands as needed

4. **Branch Rules**:
   - Update the `only` and `rules` sections to match your branching strategy

5. **AWS Configuration**:
   - Update the `AWS_CREDS_TARGET_ROLE` if using a different AWS account
   - Ensure the role has appropriate permissions for CDK deployments

#### Common Customizations

```yaml
# Change the AWS role
variables:
  AWS_CREDS_TARGET_ROLE: arn:aws:iam::YOUR_ACCOUNT_ID:role/YOUR_ROLE_NAME

# Modify test coverage requirements
E2E & Unit Tests:
  script:
    - python -m pytest --cov=. --cov-report xml:coverage.xml --junitxml=report.xml --color=yes --cov-fail-under=75  # Changed from 40%

# Add a new deployment environment
Deploy UAT:
  resource_group: uat
  when: manual
  environment:
    name: uat
  extends: .install_dependencies
  variables:
    MINIMAL_DEPLOY: "False"
  stage: Deploy UAT  # Add this stage to the stages list
  script:
    - npx cdk deploy -c environment=uat --require-approval never
  only:
    - main
```

Remember to commit and push any changes to the `.gitlab-ci.yml` file to update the pipeline configuration.
