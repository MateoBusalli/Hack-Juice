## methodology

### Steps followed
1. Navigate to the Customer Feedback page at `/#/contact`
2. Open browser DevTools (F12)
3. Fill out and submit the feedback form normally
4. Inspect the POST request to `/api/Feedbacks/` in Network tab
5. Identify `UserId` field in the request payload
6. Copy the request as fetch command
7. Modify the `UserId` parameter to target another user
8. Execute the modified fetch command in console
9. Post feedback as another user

### Techniques used
- **Parameter manipulation**
- **User ID spoofing**
- **Client-side security bypass**
- **HTTP request tampering**

### Tools used
- Web Browser
- Browser DevTools (Network tab, Console)
- JavaScript fetch API

## vulnerabilities

### Vulnerability type
- **Broken Access Control**
- **Insecure Direct Object Reference**
- **Missing Authorization**

### Affected components
- Feedback API endpoint (`/api/Feedbacks/`)
- User authentication/authorization system

### Severity level
- **$$\color{#FCE83A}{\text{Medium}}$$   **: Allows impersonation for feedback submission, potential for fraud and reputation manipulation

## risks

### Business impact
- **Reputation fraud**: Attackers can post fake reviews/feedback as legitimate users
- **User impersonation**: Ability to perform actions on behalf of other users
- **Trust erosion**: Users may lose confidence in the authenticity of feedback
- **Manipulation of ratings**: Attackers could modify ratings

## actions

### Risk mitigation strategies
- Remove UserId from client-controlled parameters
- Implement rate limiting on feedback submissions
- Add monitoring for suspicious feedback patterns

### Remediation fixes
- Remove `UserId` from request body
- Add authorization check: verify logged-in user matches the feedback author
- Validate session token on every API request
- Return 403 Forbidden if authorization fails
- Log all feedback submissions with IP and session details

### Best security practices
- Never trust client-provided user identifiers
- Use JWT or similar tokens for API authentication
- Validate authorization on every server-side operation
- Regular security audits of all API endpoints

### Flag
- 42adbd9f05c05cc0beecb455fa12e9e36a7fb1389
