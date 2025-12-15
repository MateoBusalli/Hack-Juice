## methodology

### Steps followed
1. Navigate to the `/ftp/` directory
2. Identify restricted file `eastere.gg`
3. Attempt to access the file directly
4. Observe file type restriction preventing download
5. Analyze URL structure and file extension validation
6. Apply null byte injection technique
7. Modify URL to: `/#/ftp/eastere.gg%2500.md`
8. Successfully bypass file type restriction and access the file

### Techniques used
- **Enumeration**
- **URL exploration**
- **Null byte injection**
- **Path traversal**

### Tools used
- Web Browser
- URL encoding knowledge
- Keyboard

## vulnerabilities

### Vulnerability type
- **Broken Access Control**
- **Null Byte Injection**
- **Improper Input Validation**

### Affected components
- File download system
- File type validation mechanism
- FTP/file serving endpoint
- Input sanitization layer

### Severity level
- **$$\color{#FCE83A}{\text{Medium}}$$**: Allows bypassing file type restrictions to access protected files

## risks

### Business impact
- **Unauthorized file access**: Users can download files intended to be restricted
- **Information disclosure**: Access to potentially sensitive files and configurations
- **Security control bypass**: Demonstrates ineffective access controls
- **Data leakage**: Hidden or sensitive files may be exposed

## actions

### Risk mitigation strategies
- Implement whitelist based file access controls
- Implement access control lists for file access
- Regular security audits of file serving mechanisms

### Remediation fixes
- Implement proper encoding handling (decode before validation)
- Reject requests containing null bytes, encoded characters, or suspicious patterns
- Implement file access authentication and authorization
- Validate against whitelist of allowed file types and paths

### Best security practices
- Never rely solely on client-side or URL-based file type validation
- Store sensitive files outside web-accessible directories
- Implement proper access controls with authentication
