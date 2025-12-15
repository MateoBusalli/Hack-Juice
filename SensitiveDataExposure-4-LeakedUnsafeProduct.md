## methodology

### Steps followed
1. Use SQL injection from Injection-3-DatabaseSchema challenge to access all products
2. Query URL: `https://ctf.juice.cyber.epitest.eu/rest/products/search?q=')) UNION SELECT '1', '2', '3', '4', '5', '6', '7', '8', '9' FROM sqlite_master--`
3. Filter products where `deletedAt` is not null (deleted products)
4. Identify suspicious product: `Rippertuer Special Juice` (id: 11)
5. Read description: "This item has been made unavailable because of lack of safety standards"
6. Search Google for: "Rippertuer Special Juice ingredients"
7. Find Pastebin link: https://pastebin.com/90dUgd7s
8. Analyze ingredient list on Pastebin
9. Identify dangerous combination in Hueteroneel description: "this coupled with Eurogium Edule was sometimes found fatal"
10. Identify unsafe ingredients: Hueteroneel and Eurogium Edule

### Techniques used
- **SQL Injection**
- **OSINT**
- **Data analysis**
- **Information correlation**

### Tools used
- Web Browser
- Google Search
- Keyboard
- Pastebin

## vulnerabilities

### Vulnerability type
- **Sensitive Data Exposure**
- **SQL Injection**
- **Information Leakage**

### Affected components
- Product database
- SQL query construction
- External information disclosure (Pastebin)
- Product safety information management

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Exposes dangerous product information and enables SQL injection to access all data including deleted records

## risks

### Business impact
- **Reputational catastrophe**: Public knowledge of selling dangerous products
- **Public safety concern**: Information about fatal ingredient combinations
- **Regulatory fines**: Food safety violations
- **Brand destruction**: Permanent damage to company reputation
- **Criminal liability**: Potential criminal charges for knowing distribution of unsafe products

## actions

### Risk mitigation strategies
- Fix SQL injection vulnerabilities
- Properly delete sensitive records
- Implement proper incident response for product recalls
- Remove external information leaks
- Secure all historical product data
- Legal review of exposed information

### Remediation fixes
- Fix SQL injection
- Properly handle deleted records
- Delete old product data completely
- Contact Pastebin to remove sensitive content
- Ensure no other sensitive info in deleted records
- Restrict access to deleted records
- Prevent SELECT on deleted records

### Best security practices
- Never rely on soft deletion for security sensitive data
- Hard delete or encrypt sensitive deleted records
- Regular audits for information leaks on external sites
- Implement proper product recall procedures
- Legal and compliance review for all product safety incidents
- Monitor for brand mentions and information leaks online
- Implement proper incident response procedures
- Regular security audits of database access patterns
- Fix all SQL injection vulnerabilities