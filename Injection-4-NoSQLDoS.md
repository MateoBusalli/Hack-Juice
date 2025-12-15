## methodology

### Steps followed
1. Open the browser console (F12)
2. Identify the product reviews endpoint `/rest/products/{productId}/reviews` as vulnerable to NoSQL injection
3. Craft a payload that causes server side delay: `sleep(1000);sleep(1001)`
4. Execute the payload to `/rest/products/sleep(2001)/reviews`
6. Challenge is solved when query execution time exceeds 2000ms

### Techniques used
- **NoSQL Command Injection**
- **JavaScript Code Injection in MongoDB $where clause**
- **Denial of Service attack**
- **Timing-based exploitation**

### Tools used
- Web Browser
- Browser Console (DevTools)
- Fetch API

## vulnerabilities

### Vulnerability type
- **NoSQL Injection**
- **Code Injection**
- **Denial of Service (DoS)**

### Affected components
- Product reviews endpoint
- MongoDB query construction
- User input validation layer
- `$where` clause execution context

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Allows server resource exhaustion and denial of service attacks, affecting availability for all users

## risks

### Business impact
- **Service disruption**: Server resources blocked during sleep execution
- **Service degradation**: Affects all users trying to access the application
- **Availability loss**: Critical business functionality becomes unavailable
- **Reputational damage**: Service outages damage user trust and brand credibility

## actions

### Risk mitigation strategies
- Replace all `$where` clauses with native MongoDB operators
- Implement strict input validation for all URL parameters
- Deploy query timeout limits to prevent long running operations
- Implement rate limiting on API endpoints

### Remediation fixes
- Convert MongoDB queries to use native operators instead of `$where`:
- Add input validation
- Configure MongoDB to disable `$where` operator if not needed
- Implement query execution time limits

### Best security practices
- Never use `$where` with user input
- Always validate URL parameters
- Use parameterized queries and native MongoDB operators
- Implement query timeout and rate limiting mechanisms
- Regular security code reviews focusing on database query construction
- Monitor query execution times and alert on anomalies
