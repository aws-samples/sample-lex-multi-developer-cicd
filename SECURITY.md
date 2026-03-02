# Security

## Reporting Security Issues

If you discover a potential security issue in this project, please notify AWS Security via our [vulnerability reporting page](https://aws.amazon.com/security/vulnerability-reporting/). Please do **not** create a public GitHub issue.

## Security Best Practices for Using This Sample

This is sample code intended for educational and demonstration purposes. Before using this code in a production environment, please consider the following security best practices:

### 1. Authentication and Authorization

- **IAM Roles**: This sample uses IAM roles for AWS service authentication. Ensure you follow the principle of least privilege when configuring IAM policies.
- **API Gateway**: If exposing your Lex bot via API Gateway, implement proper authentication (API keys, AWS IAM, Cognito, or custom authorizers).
- **Bot Access**: Restrict access to your Lex bot to only authorized users and applications.

### 2. Data Protection

- **Encryption at Rest**: This sample enables KMS encryption for CloudWatch Logs. Ensure all sensitive data is encrypted at rest.
- **Encryption in Transit**: Always use HTTPS/TLS for data transmission.
- **PII Handling**: The sample includes data protection policies to strip PII from logs. Review and customize these policies for your use case.
- **Data Retention**: Configure appropriate log retention periods and implement data deletion policies.

### 3. Network Security

- **VPC Configuration**: Consider deploying Lambda functions within a VPC for additional network isolation.
- **Security Groups**: Use security groups to control inbound and outbound traffic.
- **Private Endpoints**: Use VPC endpoints for AWS services when possible.

### 4. Secrets Management

- **No Hardcoded Secrets**: Never hardcode credentials, API keys, or secrets in your code.
- **AWS Secrets Manager**: Use AWS Secrets Manager or AWS Systems Manager Parameter Store for managing secrets.
- **Environment Variables**: Use environment variables for configuration, but avoid storing sensitive data in them.

### 5. Dependency Management

- **Keep Dependencies Updated**: Regularly update dependencies to patch known vulnerabilities.
- **Vulnerability Scanning**: Use tools like `pip-audit`, `safety`, or AWS CodeGuru to scan for vulnerable dependencies.
- **Lock Files**: Commit lock files (`poetry.lock`, `package-lock.json`) to ensure consistent dependency versions.

### 6. Input Validation

- **Validate All Inputs**: Always validate and sanitize user inputs in your Lambda functions.
- **Lex Slot Validation**: Use Lex slot type validation and custom validation logic.
- **SQL Injection**: If using databases, use parameterized queries to prevent SQL injection.

### 7. Logging and Monitoring

- **CloudWatch Logs**: Enable comprehensive logging for debugging and security monitoring.
- **AWS X-Ray**: Use X-Ray tracing (enabled in this sample) for request tracking and performance monitoring.
- **CloudWatch Alarms**: Set up alarms for suspicious activities or errors.
- **AWS CloudTrail**: Enable CloudTrail for API call auditing.

### 8. CI/CD Security

- **Secure Pipelines**: Protect your CI/CD pipelines with proper access controls.
- **Secrets in CI/CD**: Use GitLab CI/CD variables or similar mechanisms for secrets, never commit them to code.
- **Code Scanning**: Integrate SAST (Static Application Security Testing) tools into your pipeline.
- **Dependency Scanning**: Scan dependencies for vulnerabilities in your CI/CD pipeline.

### 9. Lambda Function Security

- **Least Privilege**: Grant Lambda functions only the permissions they need.
- **Function Timeout**: Set appropriate timeout values to prevent resource exhaustion.
- **Memory Limits**: Configure appropriate memory limits.
- **Dead Letter Queues**: Use DLQs for failed invocations to prevent data loss.
- **Reserved Concurrency**: Set reserved concurrency to prevent runaway costs.

### 10. Bot-Specific Security

- **Rate Limiting**: Implement rate limiting to prevent abuse.
- **Session Management**: Implement secure session management and timeout policies.
- **Content Filtering**: Validate and filter bot responses to prevent injection attacks.
- **Conversation Logging**: Be mindful of what conversation data you log and retain.

## Security Features Included in This Sample

✅ **KMS Encryption**: CloudWatch Logs are encrypted with KMS keys with automatic key rotation enabled.

✅ **PII Data Protection**: Data protection policies strip PII (email addresses, driver's licenses, custom employee IDs) from logs.

✅ **IAM Least Privilege**: IAM roles follow the principle of least privilege with specific resource ARNs.

✅ **X-Ray Tracing**: AWS X-Ray tracing is enabled for observability and security monitoring.

✅ **Secure Expression Evaluation**: Lex conditional expressions are evaluated using a safe AST parser instead of `eval()`.

✅ **No Hardcoded Credentials**: No AWS credentials, API keys, or secrets are hardcoded in the code.

## Customization Required

Before deploying this sample to production, you **must**:

1. Replace placeholder values:
   - `<YOUR_AWS_ACCOUNT_ID>` in `.gitlab-ci.yml`
   - `YOUR-API-ID` in `artillery-load-test.yaml`

2. Review and customize:
   - IAM policies for your specific use case
   - Data protection policies for your PII requirements
   - Log retention periods
   - Lambda timeout and memory settings

3. Implement additional security controls:
   - API authentication and authorization
   - Rate limiting
   - Input validation specific to your intents
   - Monitoring and alerting

## Compliance

This sample code is provided as-is for educational purposes. It is your responsibility to ensure compliance with:

- Your organization's security policies
- Industry regulations (HIPAA, PCI-DSS, GDPR, etc.)
- AWS compliance requirements
- Data residency and sovereignty requirements

## Additional Resources

- [AWS Security Best Practices](https://aws.amazon.com/architecture/security-identity-compliance/)
- [AWS Well-Architected Framework - Security Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
- [Amazon Lex Security](https://docs.aws.amazon.com/lex/latest/dg/security.html)
- [AWS Lambda Security](https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html)
- [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

## License

This sample code is made available under the MIT-0 license. See the LICENSE file.
