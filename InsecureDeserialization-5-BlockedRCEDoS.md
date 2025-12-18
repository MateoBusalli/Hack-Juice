## methodology

### Steps followed
1. Login to the application as admin
2. Check for whoami request in network to get bearer token
3. Navigate to `/api-docs` and enter the bearer token in "Authorize"
4. Expand `POST/orders` and click on `Try it out`
5. Create a payload that causes an infinite loop: replace the `orderLinesData` value `"(function dos() { while(true); })()"`
 - Full payload:
   ```json
    {
    "cid": "JS0815DE",
    "orderLines": [
      {
        "productId": 8,
        "quantity": 500,
        "customerReference": "PO0000001"
      }
    ],
    "orderLinesData": "(function dos() { while(true); })()"
    }
   ```
6. The infinite loop payload triggers the RCE protection mechanism

### Techniques used
- **Remote Code Execution (RCE)**
- **Denial of Service (DoS)**
- **Infinite loop injection**
- **InsecureDeserialization**
- **Resource Exhaustion Attack**

### Tools used
- Web Browser
- Browser Console (F12)
- API documentation exploration

## vulnerabilities

### Vulnerability type
- **Remote Code Execution (RCE)**
- **Insufficient Input Validation**

### Affected components
- `/b2b/v2/orders` endpoint
- `orderLinesData` parameter processing

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Attempted RCE mitigated by timeout mechanism but still demonstrates vulnerable code path

## risks

### Business impact
- **Server compromise**: Successful RCE could lead to complete server takeover
- **Denial of Service**: Infinite loops can exhaust server resources
- **Data breach**: Code execution allows access to sensitive data and credentials
- **Business disruption**: Service downtime impacts customer operations

## actions

### Risk mitigation strategies
- Remove code evaluation functionality from production endpoints
- Implement strict input validation  for all API parameters
- Implement comprehensive logging and monitoring for suspicious activities
- Add web application firewall to detect and block malicious payloads

### Remediation fixes
- Implement whitelist based validation for order data format
- Add timeout protection
- Use schema validation to validate order data structure
- Add input length limits to prevent payload injection
- Use parameterized queries for any database operations

### Best security practices
- Never execute untrusted user input as code
- Use static code analysis tools to detect dangerous patterns
- Conduct regular security code reviews
- Implement proper authentication and authorization
- Monitor for abnormal CPU usage patterns indicating DoS attempts