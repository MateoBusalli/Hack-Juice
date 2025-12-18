## methodology

### Steps followed
1. Navigate to product search page at `/#/search`
2. Select any product and locate the reviews section
3. Open browser DevTools (F12)
4. Write and submit a product review normally
5. Inspect the PUT request to `/rest/products/24/reviews` in Network tab
6. Copy the request as fetch command
7. Modify the request body to include `UserId` field
8. Set `UserId` to target user (e.g., 1 for admin)
9. Adjust HTTP method to PUT if necessary
10. Execute modified fetch command in console
11. Successfully post review as another user

### Techniques used
- **Parameter manipulation**
- **User ID spoofing**
- **HTTP request tampering**
- **Authorization bypass**

### Tools used
- Web Browser
- Browser DevTools (Network tab, Console)
- JavaScript fetch API

## vulnerabilities

### Vulnerability type
- **Broken Access Control**
- **Insecure Direct Object Reference**

### Affected components
- Product review API endpoint (`/rest/products/{id}/reviews`)
- Authorization system
- API parameter validation
- User session management

### Severity level
- **$$\color{#FCE83A}{\text{Medium}}$$**: Enables review fraud, reputation manipulation, and user impersonation

## risks

### Business impact
- **Review fraud**: Fake reviews posted under legitimate user accounts
- **Reputation damage**: Product ratings can be artificially manipulated
- **Customer trust erosion**: Authenticity of reviews becomes questionable
- **Competitive manipulation**: Competitors could post negative reviews
- **Legal exposure**: Fraudulent reviews could result in legal action
- **Revenue impact**: Manipulated reviews affect purchasing decisions

## actions

### Risk mitigation strategies
- Extract user identity from authenticated session only
- Whitelist allowed request parameters
- Implement review verification mechanisms
- Monitor for unusual review patterns

### Remediation fixes
- Remove client-controlled `UserId` parameter from API
- Implement parameter whitelisting to reject unexpected fields
- Add authorization middleware: verify user owns the review
- Implement one review per user per product method
- Return 403 Forbidden for unauthorized attempts

### Best security practices
- Use parameter whitelisting instead of blacklisting
- Implement verified purchase badges for reviews
- Use rate limiting to prevent review spam
- Regular security testing of all API endpoints
- Implement comprehensive logging and monitoring

### Flag
- 103e0697fdee858e0fd4f26959a9c2bd02d24f4b
