## methodology

### Steps followed
1. Research username "uv0gin" using search engines
2. Use Wayback Machine to find archived social media profiles
3. Locate archived Twitter profile: https://web.archive.org/web/20200403193744/https://twitter.com/uv0gin
4. Analyze tweets and profile for personal information
5. Identify favorite movie mentioned: "Silence of the Lambs"
6. Navigate to password reset page `/#/forgot-password`
7. Enter email: `uvogin@owasp.org`
8. Enter security answer: `Silence of the Lambs`
9. Successfully reset password and gain account access

### Techniques used
- **OSINT (Open Source Intelligence)**
- **Wayback Machine exploitation**
- **Security question bypass**
- **Social media reconnaissance**

### Tools used
- Web Browser
- Wayback Machine (web.archive.org)
- Search engines

## vulnerabilities

### Vulnerability type
- **Sensitive Data Exposure**
- **Broken Authentication**
- **Predictable Security Questions**

### Affected components
- Password recovery system
- Security question mechanism
- Account recovery workflow
- Personal information protection

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Allows account takeover thanks to publicly available historical data

## risks

### Business impact
- **Account takeover**: Unauthorized access through publicly available information
- **Privacy violations**: User personal information used against them
- **Data persistence risk**: Even deleted social media data remains accessible via archives
- **Identity theft**: Attackers can impersonate legitimate users
- **Reputational damage**: Users lose trust in account security

## actions

### Risk mitigation strategies
- Eliminate security questions as password recovery method
- Implement email or SMS based verification codes
- Add multi factor authentication for password reset
- Monitor for unusual password reset patterns

### Remediation fixes
- Replace security questions with email verification
- Implement SMS verification
- Add CAPTCHA
- Limit reset attempts
- Require second factor for account recovery
- Alert users when password reset is initiated

### Best security practices
- Never use security questions with publicly available answers
- Implement passwordless authentication
- Require multiple verification factors for account recovery
- Monitor for account takeover patterns
- Use hardware security keys for high value accounts
- Comprehensive audit logging of password reset activities