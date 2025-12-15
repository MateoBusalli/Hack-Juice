### Steps followed
1. Research target user: Bjoern Kimminich
2. Search for videos mentioning Bjoern Kimminich on YouTube
3. Watch video at https://youtu.be/Lu0-kDdtVf4?t=270
4. Identify security answer revealed in video: "Zaya"
5. Navigate to password reset page `/#/forgot-password`
6. Enter Bjoern's email: `bjoern@owasp.org`
7. Provide security answer: `Zaya`
8. Successfully reset password and gain account access

### Techniques used
- **OSINT (Open Source Intelligence)**
- **Security question bypass**
- **Social engineering**
- **Information disclosure exploitation**

### Tools used
- Web Browser
- YouTube
- Search engines

## vulnerabilities

### Vulnerability type
- **Broken Authentication**
- **Insufficient Information Protection**

### Affected components
- Password recovery system
- Security question mechanism
- User authentication flow
- Account recovery process

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Allows complete account takeover of admin account thanks to publicly available information

## risks

### Business impact
- **Account takeover**: Unauthorized access to user accounts, including administrative accounts
- **Data breach**: Access to personal user data and sensitive business information
- **Privacy violation**: Compromise of user accounts and personal information
- **Reputational damage**: Loss of user trust in the platform's security
- **Compliance issues**: Potential GDPR violations for inadequate account protection
- **Identity theft**: Attackers can impersonate legitimate users

## actions

### Risk mitigation strategies
- Remove security questions as a password recovery method
- Implement email based verification
- Use multi factor authentication for account recovery
- Monitor and log all password reset attempts
- Implement account lockout after multiple failed recovery attempts

### Remediation fixes
- Replace security questions with email based password reset with time limited tokens
- Implement SMS or authenticator app based verification for password resets
- Add CAPTCHA to password reset to prevent automated attacks
- Require secondary authentication factor for password changes
- Send notifications to users when password reset is initiated
- Implement password reset rate limiting per account

### Best security practices
- Never use security questions with answers that can be found through OSINT
- Implement passwordless authentication methods
- Use hardware security keys for high privilege accounts
- Implement risk based authentication that detects unusual account activity
- Monitor and alert on suspicious account recovery patterns