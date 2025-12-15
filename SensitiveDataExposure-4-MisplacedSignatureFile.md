## methodology

### Steps followed
1. Navigate to `/ftp/` directory
2. Browse available files
3. Locate file `acquisitions.md`
4. Access file directly via URL: `/ftp/acquisitions.md`
5. Successfully download sensitive acquisition document without authentication
6. Review acquisition information and business strategy

### Techniques used
- **Enumeration**
- **URL exploration**
- **Unauthenticated access**

### Tools used
- Web Browser
- Keyboard

## vulnerabilities

### Vulnerability type
- **Sensitive Data Exposure**
- **Missing Access Control**
- **Improper File Permissions**

### Affected components
- FTP directory access control
- File download system
- Business document storage
- Authentication/authorization for sensitive files

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Exposes confidential business acquisition documents to unauthorized parties

## risks

### Business impact
- **Confidential information leak**: Acquisition strategies and targets exposed
- **Legal liability**: Breach of confidentiality agreements with acquisition targets
- **Financial loss**: Failed acquisitions, inflated purchase prices
- **Trust breakdown**: Partners and acquisition targets lose confidence
- **Shareholder lawsuits**: Stock price impact from leaked sensitive information

## actions

### Risk mitigation strategies
- Remove sensitive documents from web accessible directories
- Implement authentication for all file access
- Move confidential files to secure & encrypted storage
- Regular audits of FTP directory contents
- Implement access logging and monitoring

### Remediation fixes
- Remove sensitive files from FTP
- Implement authentication
- Block direct file access
- Encrypt sensitive files
- Log all file access attempts

### Best security practices
- Never store confidential documents in web accessible directories
- Encrypt sensitive documents at rest
- Regular security audits of file storage locations
- Use DRM for highly sensitive docs
- Use secure file sharing platforms
- Monitor for unauthorized access attempts