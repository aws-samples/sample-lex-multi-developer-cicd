# CI/CD Release Process

# Code Release Process

Our development workflow ensures that code changes are thoroughly tested and reviewed before they reach production. This document provides an overview of our trunk-based branching strategy, the CI/CD process, and the steps to deploy code to different environments.

## Branching Strategy

We utilize a trunk-based git branch strategy:

1. All development work is branched off of the `main` branch.
2. Developers work on their individual branches for feature development, bug fixes, hot fixes, or any other changes.

## Continuous Integration and Deployment (CI/CD)

Once a developer is ready to merge their changes, they create a pull request (PR) targeting the `main` branch:

1. On creation of a PR, our CI/CD pipeline automatically kicks in:

    - A new ephemeral environment is spun up.
    - Automated tests are run within this environment.

        ![Feature Pipeline](feature.png)

2. If all automated tests pass and a team member reviews and approves the PR:

    - The PR can be merged into the `main` branch.
    - Once merged, the changes are automatically deployed to a shared "dev" environment.

  

## Releasing to Staging and Production

To promote code changes beyond the "dev" environment, follow these steps:

1. **Creating a Release in GitLab**:
    
    - A team member must manually create a new release within GitLab.
    
        ![Release](release.png)

2. **Deploying to Staging**:

    - After the release is created, you can choose to deploy it to the staging environment.
    
        ![prod](prod.png)

3. **Deploying to Production**:

    - Once the changes have been tested and approved in the staging environment, they can be deployed to the production environment.
    
     

---

