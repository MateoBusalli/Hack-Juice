## methodology

### Steps followed
1. Navigate to `/ftp/` directory
2. Discover file `coupons_2013.md.bak` (backup of coupon file)
3. Attempt direct download (blocked by file type restriction)
4. Apply null byte injection technique
5. Modify URL to: `/ftp/coupons_2013.md.bak%2500.md`
6. Bypass file type validation using encoded null byte
7. Successfully download sales backup file containing historical coupon codes
8. Analyze coupon codes and discount patterns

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
- File type validation mechanism
- FTP directory security
- Coupon code storage

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Exposes historical coupon codes and discount patterns enabling potential coupon fraud

## risks

### Business impact
- **Coupon code exposure**: Historical promotional codes revealed
- **Discount pattern analysis**: Attackers understand coupon structure and generation logic
- **Coupon forgery facilitation**: Knowledge of format enables creating fake coupons
- **Marketing intelligence leak**: Promotional strategies and discount patterns exposed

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