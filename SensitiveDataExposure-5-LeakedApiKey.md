## methodology

### Steps followed
1. Navigate to OWASP Juice Shop social media profiles (Twitter, Facebook)
2. Identify automated posts from the application
3. Find GitHub repository link in social media post
4. Access GitHub repository: https://github.com/juice-shop/juice-shop/releases/tag/v18.0.0
5. Navigate to release v18.0.0 page
6. Click "Compare changes" to see differences from previous version (v17.9.1)
7. Review changed files in the diff
8. Search for "leak" using Ctrl+F in the code changes
9. Locate `leakedApiKeyChallenge()` function
10. Extract API key from source code: `6PPi37DBxP4lDwlriuaxP15HaDJpsUXY5TspVmie`
11. Submit feedback containing the API key
12. Challenge validated

### Techniques used
- **OSINT**
- **GitHub source code analysis**
- **Diff analysis**
- **Pattern recognition**

### Tools used
- Web Browser
- GitHub (version control platform)
- Social media (Twitter, Facebook)
- Search functionality (Ctrl+F)

## vulnerabilities

### Vulnerability type
- **Sensitive Data Exposure**
- **Key Management**
- **Information Disclosure**

### Affected components
- Source code repository
- API key management
- Secret management practices
- Version control hygiene
- Social media automated posting

### Severity level
- **$$\color{#FF3838}{\text{Critical}}$$**: Hard coded API key exposed in public repository allowing unauthorized API access

## risks

### Business impact
- **Unauthorized API access**: Attackers can use leaked API key for malicious purposes
- **Service abuse**: API rate limits exhausted, service degradation
- **Financial loss**: Paid API services charged to exposed key
- **Data breach**: API key may provide access to sensitive customer data
- **Quota exhaustion**: API quotas consumed by attackers
- **Service disruption**: Key revocation causes application downtime
- **Reputational damage**: Public knowledge of API key exposure
- **Third-party liability**: Violations of API provider's terms of service

## actions

### Risk mitigation strategies
- **IMMEDIATE**: Revoke exposed API key
- Generate and deploy new API key
- Scan all repositories for secrets
- Git history cleaning to remove exposed secrets
- Monitor API usage for unauthorized access

### Remediation fixes
- Remove hard coded API keys
- Implement secrets management
- Git history cleaning

### Best security practices
- Never commit secrets, API keys, or credentials to version control
- Use environment variables for all secrets
- Implement secrets management systems
- Use .gitignore to exclude sensitive files
- Rotate API keys regularly
- Use different keys for each environment
- Implement API key restrictions
- Monitor API usage for anomalies
- Code review processes to catch hard coded secrets
- Incident response plan for exposed secrets
