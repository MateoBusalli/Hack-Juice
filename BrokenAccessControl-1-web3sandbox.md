## methodology

### Steps followed
1. Identify the target challenge name (Web3 Sandbox)
2. Navigate to the application base URL
3. Manually construct URL path using challenge title
4. Access the hidden endpoint directly

### Techniques used
- **Enumeration**: Discovering hidden or unlinked resources
- **Direct URL access**: Bypassing navigation controls by directly accessing URL paths
- **OSINT**: Using publicly available challenge names to guess endpoints

### Tools used
- Web Browser
- Keyboard

## vulnerabilities

### Vulnerability type
- **Broken Access Control**

### Affected components
- Web application routing system
- URL-based access control mechanism
- Frontend navigation controls

### Severity level
- **$$\color{#56F000}{\text{Low}}$$**: No authentication bypass or data exposure, but demonstrates weak access control

## risks

### Business impact
- **Unauthorized access**
- **Security by obscurity failure**
- **Information disclosure**
- **Reputational damage**

## actions

### Risk mitigation strategies
- Implement proper server-side access control for all endpoints
- Regular security audits to identify improperly protected endpoints

### Remediation fixes
- Add authentication checks on the `/web3-sandbox` endpoint
- Implement middleware to verify user privileges before rendering protected pages
- Return 401/403 HTTP status codes for unauthorized access attempts
- Log unauthorized access attempts for security monitoring

### Best security practices
- Never rely on URL obscurity as a security measure
- Conduct regular pentest to identify access control weaknesses