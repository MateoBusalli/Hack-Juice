## methodology

### Steps followed
1. Navigate to product search functionality
2. Identify search parameter as potential SQL injection point
3. Determine number of columns in original query through trial and error
4. Test UNION SELECT with increasing column counts until no error occurs
5. Craft UNION injection payload: `x')) UNION SELECT '1', '2', '3', '4', '5', '6', '7', '8', '9' FROM sqlite_master--`
6. Inject directly into API endpoint `/rest/products/search?q=`
7. Full URL: `https://ctf.juice.cyber.epitest.eu/rest/products/search?q=x')) UNION SELECT '1', '2', '3', '4', '5', '6', '7', '8', '9' FROM sqlite_master--`
8. Successfully retrieve database schema from `sqlite_master` system table
9. Analyze returned schema information

### Techniques used
- **SQL Injection**
- **UNION based SQL injection**
- **Schema enumeration**
- **Column count detection**

### Tools used
- Web Browser
- URL manipulation
- Keyboard

## vulnerabilities

### Vulnerability type
- **Injection**
- **Information Disclosure**

### Affected components
- Product search API endpoint (`/rest/products/search`)
- Database query construction
- Input validation layer
- SQL query builder

### Severity level
- **$$\color{#FF3838}{\text{Critical}}$$**: Complete database schema exposure allows targeted attacks on all tables

## risks

### Business impact
- **Complete database structure exposure**: Attackers gain full knowledge of data model
- **Enables advanced attacks**: Schema knowledge facilitates data extraction and manipulation
- **Data breach**: Foundation for extracting all database contents
- **Intellectual property theft**: Database design reveals business logic
- **Escalation potential**: Schema information enables privilege escalation

## actions

### Risk mitigation strategies
- Implement parameterized queries for all database operations
- Deploy web app firewall with SQL injection detection
- Implement input validation
- Enable database activity monitoring

### Remediation fixes
- Replace with parameterized queries
- Add whitelist allowed characters in search
- Escape special characters
- Use database prepared statement API
- Remove direct SQL access
- Restrict application user from accessing system tables
- Don't expose database errors to users
- Limit API requests per user or IP

### Best security practices
- Never concatenate user input into SQL queries
- Always use parameterized queries
- Implement input validation with whitelist approach
- Disable access to system tables (sqlite_master) for application users
- Regular security audits and penetration testing
- Use database firewalls and activity monitoring