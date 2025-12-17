## methodology

### Steps followed
1. From previous challenge (see SensitiveDataExposure-4-ForgottenDevBackup) access file: `/#/ftp/package.json.bak%2500.md`
2. Download and open package.json backup file
3. Navigate to dependencies section
4. Search for each dependencies on npm website (https://www.npmjs.com/package/)
5. On `epilogue-js` package page we can read `THIS IS NOT THE MODULE YOU ARE LOOKING FOR! Please use https://github.com/dchester/epilogue! This repository exists only for security awareness and training purposes to demonstrate the issue of typosquatting!` meaning that this package is a typosquatting package
6. Send the package name to JuiceShop support

### Techniques used
- **URL exploration**
- **OSINT**
- **Dependency analysis**
- **Typosquatting detection**
- **Package verification**
- **Null byte injection**

### Tools used
- Web Browser
- npm registry
- Security vulnerability databases
- Text editor (Kate)

## vulnerabilities

### Vulnerability type
- **Vulnerable Components**
- **Typosquatting**

### Affected components
- Typosquatted npm package
- Dependency management
- Package installation process

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Malicious typosquatted packages can execute arbitrary code, steal credentials, or compromise the entire application

## risks

### Business impact
- **Complete system compromise**: Malicious packages can execute arbitrary code during installation
- **Data exfiltration**: Stolen credentials, API keys, and sensitive data
- **Backdoor installation**: Persistent access for attackers
- **Supply chain compromise**: Affects all users who install the compromised package
- **Reputational damage**: Association with malware distribution
- **Legal liability**: Negligence for using unverified dependencies

## actions

### Risk mitigation strategies
- Verify all package names carefully before installation
- Implement automated dependency scanning

### Remediation fixes
- Remove typosquatted package immediately
- Install correct package
- Update package.json with correct dependency name
- Run security audit
- Review all dependencies for similar typosquatting issues
- Scan codebase for malicious code injected by typosquatted package
- Rotate all credentials and API keys potentially exposed

### Best security practices
- Always verify package names before installing dependencies
- Use official npm registry
- Check package download statistics and repository links
- Use only actively maintained packages from trusted sources
- Monitor for security advisories on all dependencies
- Regular security audits of all dependencies
