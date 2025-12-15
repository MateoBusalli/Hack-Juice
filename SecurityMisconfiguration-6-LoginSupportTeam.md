## methodology

### Steps followed
1. Navigate to `/ftp/` directory
2. Download `incident-support.kdbx` (KeePass database file)
3. Convert KeePass database to hash format: `keepass2john incident-support.kdbx > keepasshash.txt`
4. Analyze `main.js` for password policy clues using Ctrl+F search for "support"
5. Find password regex: `/(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{12,30}/`
6. Deduce password requirements: lowercase, uppercase, digit, special char, 12-30 characters
7. Create Python script to generate targeted wordlist based on password policy
8. Generate wordlist with "support" prefix + variations (see `regex_wordlist.py`)
9. Run brute force: `john --wordlist=password.txt keepasshash.txt`
10. Crack password: `Support2022!`
11. Open `incident-support.kdbx` with KeePassXC using cracked password
12. Extract credentials: `support@juice-sh.op` / `J6aVjTgOpRs@?5l!Zkq2AYnCE@RF$P`
13. Login to application with stolen support team credentials

### Techniques used
- **URL exploration**
- **Brute force attack**
- **OSINT**
- **Password cracking**
- **Intelligent wordlist generation**

### Tools used
- Web Browser
- JohnTheRipper (password cracker)
- Keepass2John (hash extractor)
- Python (wordlist generator)
- Kate (text editor)
- KeePass XC (database viewer)
- `regex_wordlist.py` (custom script)

## vulnerabilities

### Vulnerability type
- **Security Misconfiguration**
- **Sensitive Data Exposure**
- **Weak Password**

### Affected components
- File storage security
- Password database protection
- Credential storage mechanism
- Password policy enforcement
- Access control for sensitive files

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Compromises support team account thanks to exposed password database and weak password

## risks

### Business impact
- **Support account compromise**: Unauthorized access to privileged support account
- **Customer data breach**: Access to customer support tickets and personal information
- **Escalation potential**: Support accounts often have elevated privileges
- **Trust violation**: Compromise of support channels damages customer confidence
- **Regulatory issues**: Unauthorized access to customer support data (GDPR violations)
- **Operational disruption**: Attackers could manipulate or delete support tickets
- **Reputational damage**: Customers lose trust in support security

## actions

### Risk mitigation strategies
- Remove KeePass database from web accessible directories immediately
- Enforce stronger password policies with higher requirements
- Implement multi factor authentication for all privileged accounts
- Use hardware security keys for support team accounts
- Regular security audits of accessible file directories

### Remediation fixes
- Remove sensitive files from web directories
- Block file access via web server config
- Require 2FA for support accounts
- Implement enterprise password manager
- Restrict FTP directory access
- Regular audits

### Best security practices
- Never store password databases in web accessible directories
- Use hardware security keys for privileged accounts
- Implement strong password policies
- Use password managers with strong master passwords
- Enforce multi-factor authentication on privileged accounts
- Regular security scanning for exposed credentials
- Regular password rotation for privileged accounts
- Monitor for unauthorized access attempts
- Implement session timeout for privileged accounts
- Conduct regular penetration testing
