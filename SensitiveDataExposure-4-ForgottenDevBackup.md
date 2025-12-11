## methodology

### Steps followed
1. Navigate to `/ftp/` directory
2. Discover file `package.json.bak.bak` (double backup extension)
3. Attempt direct download (blocked by file type restriction)
4. Apply null byte injection technique
5. Modify URL to: `/ftp/package.json.bak.bak%2500.md`
6. Bypass file type validation using encoded null byte
7. Successfully download developer backup file
8. Analyze package.json for sensitive information, dependencies, and configuration

### Techniques used
- **Enumeration**
- **URL exploration**
- **Null byte injection**
- **Backup file exploitation**

### Tools used
- Web Browser
- URL encoding knowledge
- Keyboard

## vulnerabilities

### Vulnerability type
- **Sensitive Data Exposure**
- **Null Byte Injection**
- **Improper File Management**

### Affected components
- File download system
- Backup file management
- File type validation
- FTP directory access controls

### Severity level
- **Medium to High**: Exposes application configuration, dependencies, and potential vulnerabilities

## risks

### Business impact
- **Technology stack disclosure**: Complete list of dependencies and versions exposed
- **Configuration leakage**: Application configuration and secrets potentially exposed
- **Intellectual property theft**: Proprietary dependency choices and architecture revealed
- **Attack surface expansion**: Attackers identify vulnerable libraries to target

## actions

### Risk mitigation strategies
- Remove all backup files from production servers
- Implement automated cleanup of temporary and backup files
- Use .gitignore and deployment scripts to exclude backup files
- Restrict FTP directory access with authentication
- Regular security audits of web-accessible directories

### Remediation fixes
- Remove backup files from production
- Block backup file access in web server
- Fix null byte vulnerability
- Implement file cleanup in deployment
- Use .gitignore

### Best security practices
- Never commit backup files to version control
- Store backups in secure locations
- Implement file integrity monitoring
- Regular security scans for exposed sensitive files
- Use deployment tools that exclude unwanted files
- Regular audits of web-accessible directories