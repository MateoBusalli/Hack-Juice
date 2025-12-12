## methodology

### Steps followed
1. Navigate to the order tracking page at `/#/track-result`
2. Identify the track-order endpoint `/rest/track-order/{orderId}` as vulnerable to NoSQL injection
3. Craft a payload that bypasses the query filter: `' || true || '`
5. Execute the request to `https://ctf.juice.cyber.epitest.eu/rest/track-order/' || true || '`
6. All orders in the database are returned

### Techniques used
- **NoSQL Injection**
- **Boolean-based injection**
- **Query filter bypass**
- **Data exfiltration**

### Tools used
- Web Browser
- Browser Console (DevTools)
- Fetch API

## vulnerabilities

### Vulnerability type
- **NoSQL Injection**
- **Broken Access Control**
- **Information Disclosure**

### Affected components
- Order tracking endpoint
- MongoDB `$where` clause execution
- Order ID validation layer
- Access control mechanism

### Severity level
- **High**: Allows unauthorized access to all customer orders, exposing sensitive business and personal data

## risks

### Business impact
- **Data breach**: Unauthorized access to all customer order information
- **Privacy violation**: Exposure of customer purchase history and personal details
- **Financial loss**: Access to order amounts, payment methods, and transaction details
- **Reputational damage**: Loss of customer trust

## actions

### Risk mitigation strategies
- Replace all `$where` clauses with native MongoDB operators
- Implement proper access control and authorization checks
- Use parameterized queries instead of string concatenation
- Add input validation for order ID format

### Remediation fixes
- Convert MongoDB queries to use native operators
- Add input validation
- Implement access control

### Best security practices
- Never use `$where` clauses with user input
- Always validate URL parameters
- Use MongoDB's native query operators instead of JavaScript execution
- Implement proper authorization checks for sensitive data
- Use whitelist validation for expected input formats
- Log and monitor unusual access patterns
- Regular security audits focusing on database query construction
