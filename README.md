
# Lex at Scale Builder Framework

![Bot Image](robot.png)

Are you working on a Lex bot together on a team, but find yourself often stepping on each other?  We have the answer!

This repository contains a full library of code for keeping your Lex fulfillment lambda code clean and understandable, as well as a workflow and tool set that allows each developer to deploy and manage their own bot, while seamlessly being able to merge changes with the shared bot code.  Additionally, it streamlines the process of promoting bot configurations across environments as well.

## Authors

- Ken Erwin
- Grazia Russo Lassner

## Features

- lexcli - CLI tool for exporting Lex bots as code
- Tried & tested workflow for larger development teams
- Automated flow testing
- Lex emulator for locally writing & testing Lambda code
- Python Lex dialog utilities and types library
- CI/CD example pipeline

## Getting Started

To get started, ensure you have the following installed:

- NodeJS (Tested w/22.9.0)
- AWS CDK (Tested w/2.176.0)
- Python (Tested w/3.12.8)
- Docker (Required for CDK to bundle Python Lambda functions)

## Third-Party Services

This sample code is designed to work with the following services:

### GitLab (CI/CD - Optional)

The included CI/CD pipeline uses GitLab for continuous integration and deployment.

- **Terms:** https://about.gitlab.com/terms/
- **Pricing:** https://about.gitlab.com/pricing/
- **Note:** GitLab offers a free tier. You can also adapt the pipeline to other CI/CD platforms (GitHub Actions, Jenkins, etc.) or use GitLab self-hosted.

### AWS Services (Required)

This sample uses various AWS services which will incur costs based on usage:

- Amazon Lex - Bot service
- AWS Lambda - Compute
- Amazon S3 - Storage
- AWS CloudFormation - Infrastructure as Code
- Amazon CloudWatch - Logging and monitoring
- AWS IAM - Identity and access management

**AWS Pricing:** https://aws.amazon.com/pricing/  
**AWS Service Terms:** https://aws.amazon.com/service-terms/

You should be familiar with AWS pricing and confirm that your use case fits within your budget before deploying this sample.

### Artillery (Load Testing - Optional)

The included load testing configuration uses Artillery, an open-source load testing tool.

- **GitHub:** https://github.com/artilleryio/artillery
- **License:** MPL-2.0 (Open Source)
- **Artillery Pricing:** https://www.artillery.io/pricing
- **Note:** Artillery Core is free. Artillery Cloud (optional paid features) has additional pricing.

## Lambda Dependencies

This repository uses the Lex Helper library for Lambda fulfillment functions.

### About Lex Helper

The Lex Helper library is an extensive collection of functions and classes that make it easier to work with Lex. It's designed to make building Lex fulfillment lambdas easier, more efficient, understandable, and consistent.

For more information, visit: https://aws.github.io/lex-helper/

### Installation

The lex_helper library is installed from PyPI and will be automatically installed when you build the Lambda function:

```bash
cd lambdas/fulfillment_function
poetry install
```

**Current version:** This sample uses lex-helper v0.0.3 from PyPI.

### Using a Different Version

If you need to use a specific version or the latest development version from GitHub:

**Option 1: Specific PyPI version**
```toml
# In lambdas/fulfillment_function/pyproject.toml
lex-helper = "0.0.3"  # Pin to specific version
```

**Option 2: Latest from GitHub**
```toml
# In lambdas/fulfillment_function/pyproject.toml
lex-helper = { git = "https://github.com/aws/lex-helper.git", branch = "main" }
```

**Option 3: Specific GitHub tag**
```toml
# In lambdas/fulfillment_function/pyproject.toml
lex-helper = { git = "https://github.com/aws/lex-helper.git", tag = "v0.0.3" }
```

After changing the version, run:
```bash
cd lambdas/fulfillment_function
poetry lock
poetry install
```

### Building Lambda Packages

Lambda packages are built automatically by AWS CDK during deployment. The CDK will:
1. Install dependencies from PyPI (including lex-helper)
2. Package the Lambda function code
3. Deploy to AWS Lambda

No pre-built artifacts are included in this repository - all dependencies are installed fresh during deployment.

## Table of Contents

- [CI/CD Release Process](docs/release_process.md)
- [CI/CD Pipeline Configuration](README-CI-CD.md)
- [AWS IAM Role Setup for GitLab](README-ISENGARD.md)

## Setting up a full environment

### Gitlab Setup

- Create a GitLab Repository or use an existing one
- Ensure your project code is pushed to this repository
- Configure GitLab CI/CD Variables
  Navigate to GitLab project → Settings → CI/CD → Variables and add the following variables:
  - AWS_REGION: us-east-1 (already defined in your YAML)
  - AWS_DEFAULT_REGION: us-east-1 (already defined in your YAML)
  - CENT_AUTHORIZER_FLAG: Set as needed for your environment
  - Any other environment-specific secrets your application needs

- Set up Branch Protection Rules
    Navigate to your GitLab project → Settings → Repository → Protected Branches and Protect your main branch to ensure proper workflow

### Understanding the included .gitlab-ci.yml File

The `.gitlab-ci.yml` file in the root of the repository defines the CI/CD pipeline for this project. This file:

- Defines the stages of the pipeline (testing, deployment to different environments)
- Configures the Docker image used for building and testing
- Sets environment variables used throughout the pipeline:
  - `AWS_REGION` and `AWS_DEFAULT_REGION`: Set to us-east-1 for AWS operations
  - `AWS_CREDS_TARGET_ROLE`: The IAM role used for AWS authentication
  - `ENVIRONMENT_NAME`: Dynamic name for ephemeral environments
- Specifies when and how to:
  - Run automated tests
  - Deploy to ephemeral environments for feature branches
  - Deploy to development, staging, and production environments
  - Create releases
- Includes rules for when each job should run (e.g., only on main branch, only for tags)

### Isengard Setup

In order to authenticate from Gitlab to your Isengard account, you'll need to create a role for AWS Credential Vendor to use. Please see our [AWS IAM Role Setup for GitLab](README-ISENGARD.md) guide for detailed instructions on deploying the included CloudFormation template.

After setting up the role, update the `AWS_CREDS_TARGET_ROLE` variable in your `.gitlab-ci.yml` file with the ARN of the newly created role.

```bash
aws cloudformation deploy --template-file aws-credential-vendor-cft.yaml --stack-name GitlabStack --capabilities CAPABILITY_NAMED_IAM --region us-east-1
```

Make sure you've installed the necessary tools (Run this PowerShell Script): [SetupForDevelopment.ps1](PowerShell Setup Script)

## Configuring PIP

Pip install: (This installs the Python packages needed for CDK)

``` bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

Finally deploy:

``` bash
cdk deploy -c environment=yourname --outputs-file ./cdk-outputs.json
```

## To delete your stack

``` bash
cdk destroy -c environment=yourname
```

## Extra Advice

### Updating lex-export

You can run:

interactive bot export to ensure only required intents/slots are updated (RECOMMENDED). You will be required to provide input (y/n) for each intent that differs from your local repository
``` python lexcli.py export <YOUR ENV> ```

to automatically update the lex-export folder (which is what CDK is deploying)
```python ./bot_export.py --version DRAFT```

if you want to download a bot that has been deployed to a specific user's environment, you can use also add the environment tag
```python ./bot_export.py --version DRAFT --environment <YOUR ENV>```

### Pre-Commit Hooks

If you'd like to go the extra mile, and have nice pre-commit hooks:

``` bash
pre-commit install
```

### Tailing Cloudwatch Logs

```cw tail --region=us-east-1 -f /aws/lambda/<YOUR ENV>-fulfillment-lambda /aws/lambda/<YOUR ENV>-service-lambda  /aws/lex/<YOUR ENV>-conversation-logs```

And if you want standardized git commit messages, set up commitizen!
<https://commitizen-tools.github.io/commitizen/>

## Guide to making an intent

### Making the Intent

1. Ensure under the Intent "editor" that you have "Code hooks - Use a Lambda function for initialization and validation" checked.

## lexcli

You can tail all the logs with this tool:
```.\lexcli logs environmentName```

You can additionally narrow it down to conversation, fulfillment, or service logs, via:
```.\lexcli logs environmentName --conversation```

# Deploy to Staging and Production

**Note**: Configure appropriate access controls for staging and production deployments

1. Login to your GitLab instance
2. Navigate to your project repository
3. Select Deployment ->  Releases from Left Menu Side Bar
4. Click on New Release![Alt text](images/newRelease.png)
5. Create New Tag Name as per [Versioning](#versioning)![Alt text](images/newVersion.png)
6. Select the branch (Unless it is a hot fix, it will remain main)
7. Fill in Release Title, Release Notes and Click **Create Release** button in the bottom left of the page
8. Go to CI/CD --> Pipeline
9. Select Tags --> Find version tag which you want to deploy![Alt text](images/FindTag.png)
10. Click "blocked button" corresponding to the tag, Click "Play All (Manual Button)" corresponding to the deployment stage![Alt text](images/DeploySIProd.png)

# Versioning

We follow Semantic Versioning for any deployment to Staging or Production

Ref: <https://semver.org/>

Given a version number MAJOR.MINOR.PATCH, increment the:

- MAJOR version when you make incompatible API changes or it is an yearly version after last production deployment
- MINOR version after production deployment
- PATCH version when you make backward compatible bug fixes

### **Cases 1:**

1.0.0 - Version in production<BR>
1.1.0 - Version in Staging

There is a bug in production, the hot fix version should be 1.0.1 (not 1.1.1)

### **Case 2:**

1.1.0 - version in production<BR>
1.2.0 - version in Staging<BR>

There is a bug in Staging, the bug fix version should be 1.2.1

### **Case 3:**

1.1.0 - version in production<BR>
1.1.1 - version in Staging<BR>

There is a bug in Production. This should be marked **invalid case**, since if the version deployed in production is 1.1.0, then the version in Staging should be 1.2.0 not 1.1.1

# Load Testing (Optional)

This repository includes an Artillery load testing configuration for testing your deployed bot's API endpoints. Load testing is optional and not required for core functionality.

Install artillery and faker:
```npm install artillery```
```npm install @faker-js/faker```

**Note:** Artillery is an open-source load testing tool (MPL-2.0 license). Artillery Core is free to use. For Artillery Cloud features, see pricing at https://www.artillery.io/pricing.

Within artillery-load-test.yaml, replace the target with your API gateway endpoint. Under authorization, update the bearer token. Then run:

```$env:DEBUG="http"; artillery run .\artillery-load-test.yaml```

# Analytics of bot performance

Run ```python lexcli.py analytics-test Name_Of_Gold_Test_Set Name_Of_Bot_Environment DRAFT_Or_Number_Of_Bot_Version```

So example:

```python lexcli.py analytics-test BookCar kerwin 7```

This would look in the folder "golden_test_sets/data" under at the top of the repo for a file named Flight_Topic (same CSV format as what Lex Test Workbench eats).

It would then run the test against version 7 of the bot named kerwin, and output the results to the console.  It will also compare the results against a
saved baseline.  If you would like to update the baseline, just pass --update_baseline when you run it.

Like:

```python lexcli.py analytics-test BookCar kerwin 7 --update_baseline```

# Manual Switch Over Procedure

1. Login into AWS Console
2. Goto S3 service
3. Go to bucket ```virtual-assist-health-check-<environ_prefix>-<account-number>``` <BR>**Note:** environ_prefix can have three values - dev, si and prd
4. Upload a file failover.json with below content

    ``` json
    {
        "status": "enable"
    }
    ```

# Manual Recovery Procedure after Switchover

1. Login into AWS Console
2. Goto S3 service
3. Go to bucket ```virtual-assist-health-check-<environ_prefix>-west-<account-number>``` <BR>**Note:** environ_prefix can have three values - dev, si and prd
4. Remove the file failover.json or upload failover.json with below content

    ``` json
    {
        "status": "disable"
    }
    ```

# Mock API Notes

The Mock API is used for testing the bot without hitting external APIs.  Below is information on what data is available to
use for each mocked endpoint.

# Tutorial

Hi, welcome to a demo of the AWS Lex-at-Scale builder framework!  One of the most common issues that we've seen with teams implementing Lex, is that developers often accidentally stepping on each other when collaborating on a bot.  To fix that, we've created a workflow and tool set that allows each developer to deploy and manage their own bot, while seamlessly being able to merge changes with the shared bot code.  Not only that, but it also gives us the ability to promote bot configurations across environments as well.  Let's go ahead and get started.

First, let's look at our existing bots, we have one for dev, qa, and production.  Let's pretend we're a new developer on the team, asked to modify utterances for one of the intents.  We've started by cloning the sample-lex-multi-developer-cicd repository.  Next, let's create a new branch to start working on our changes.  

Now, let's use CDK to deploy our own Lex bot, which will have all of the same configuration as the dev bot.  Please note that while this example uses CDK, some customers are doing a very similar process but with Terraform.

Alright, now that we've deployed our bot, let's find it in the AWS console.  

Next, let's pick one of the intents, and modify some of the utterances.  At this point, we can make any other changes we'd like to in the console, we could add new intents, slots, change the overall bot configuration, really anything that we'd like, without worrying about messing up anyone else's bot.  Once we're finished, let's run a CLI tool called "lexcli" to export our changes.  Underneath the hood, what this tool does is create an export of the Lex bot via the API, download the zip, extract it to a temporary directory, standardize all identifiers so that the bot can be deployed to any environment, and beautiful the JSON files so that they're easily reviewable during a merge request.  

Alright, the lexcli tool is asking us which of the changes we've made in our deployed bot we'd like to export.  We'll select all of them, and if we look at the git diff, we'll see that the changes have been exported.  Now, let's go ahead and commit these changes, and push them to a branch.

Next, in our CI/CD tool (in this case Gitlab), we'll create a pull request to merge our code into the main branch.  Once the pull request is created, the pipeline will create a brand new temporary ephemeral environment, essentially a full copy of everything we've done, and run any automated tests that we've configured against it.  These tests could be intent specific unit tests, tests to validate there are no unused slots, or even ensuring that performance of the bot hasn't decreased as a result of the changes.  If all the tests pass, we'll then be able to merge our changes into the main branch.

Once the changes are merged into main, we have it automatically deployed to our dev environment.  Once deployed to dev, the pipeline is configured with manual approval gates to promote the code to QA, and finally to production.  Other developers can also now pick up those changes for their own bots by doing a git pull from the main branch.

That's really it!  There are a handful of other features we've built into the framework, such as automatically generating static types for intents and slots for fulfillment lambda code, automated testing, a Lex emulator, etc., but this is the core workflow.  Thank you for watching!
