## methodology

### Steps followed
1. Navigate to privacy policy page at `/#/privacy-security/privacy-policy`
2. Read through the privacy policy content
3. Hover mouse over text to discover interactive elements
4. Identify glowing/highlighted words scattered throughout the text
5. Collect all glowing words in order
6. Assemble words to construct hidden URL path
7. Reconstructed URL: `https://ctf.juice.cyber.epitest.eu/we/may/also/instruct/your/reasonably/necessary/responsibility`
8. Navigate to assembled URL
9. Successfully discover hidden security policy page

### Techniques used
- **URL exploration**
- **Pattern recognition**
- **Client side analysis**

### Tools used
- Web Browser
- Visual inspection
- Mouse hover interaction

## vulnerabilities

### Vulnerability type
- **Security Through Obscurity**
- **Insufficient Access Control**

### Affected components
- Security policy page access control
- Client side URL obfuscation
- Privacy policy page implementation

### Severity level
- **$$\color{#56F000}{\text{Low}}$$**: While demonstrating weak access control, only exposes policy document with minimal business impact

## risks

### Business impact
- **False sense of security**: Hiding URLs doesn't provide real protection
- **Information disclosure**: Security policy should either be public or properly protected
- **Minimal direct damage**: Policy exposure has limited business impact

## actions

### Risk mitigation strategies
- Implement proper authentication for sensitive documents
- Make security policies appropriately public
- Use server side access controls instead of client side hiding
- Regular review of access control mechanisms

### Remediation fixes
- **If policy should be public**: Make it easily accessible with clear navigation
- **If policy should be private**: Implement proper authentication:
- Don't hide URLs in scattered text

### Best security practices
- Never rely on obscurity as a security measure
- Implement proper authentication and authorization
- Security through design, not obscurity
- Make public documents easily accessible
- Protect sensitive documents with proper access controls