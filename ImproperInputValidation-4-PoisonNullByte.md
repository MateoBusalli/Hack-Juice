## methodology

### Steps followed
1. Navigate to `/ftp/` directory
2. Identify file with restricted extension: `package.json.bak.bak`
3. Attempt direct download (blocked by file type restriction)
4. Analyze URL structure and file validation mechanism
5. Apply null byte injection technique
6. Modify URL to: `/#/ftp/package.json.bak.bak%2500.md`
7. The `%25` is URL-encoded `%`, resulting in `%00` (null byte)
8. Null byte truncates string at that point, bypassing `.md` extension check
9. Successfully download restricted file

### Techniques used
- **Null byte injection**
- **URL exploration**
- **Enumeration**
- **Input validation bypass**

### Tools used
- Web Browser
- URL encoding knowledge
- Keyboard

## vulnerabilities

### Vulnerability type
- **Improper Input Validation**
- **Null Byte Injection**
- **Path Traversal**

### Affected components
- File download system
- File type validation
- FTP file serving endpoint

### Severity level
- **Medium**: Enables access to restricted files, potential information disclosure

## risks

### Business impact
- **Information disclosure**: Access to backup files, configuration files, and sensitive data
- **Source code exposure**: Backup files may contain proprietary code or credentials
- **Configuration leakage**: Database credentials, API keys in config files
- **Intellectual property theft**: Access to proprietary business logic

## actions

### Risk mitigation strategies
- Use whitelist based file access control
- Remove sensitive files from web accessible directories
- Implement authentication for file downloads
- Regular security audits of file serving mechanisms

### Remediation fixes
- Remove null bytes before validation
- Whitelist allowed extensions
- Decode URL before validation
- Delete .bak files from production servers
- Require login for file access

### Best security practices
- Never store sensitive files in web accessible directories
- Use content type detection based on file content, not extension
- Regular cleanup of backup and temporary files
- Security testing

### Note
- This vulnerability was discovered while completing on the Easter Egg challenge