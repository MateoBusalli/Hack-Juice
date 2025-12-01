### Technique used
- Error-based information disclosure
- SQL Injection (malformed)

### Tool used
- Web Browser
- Keyboard

### Attack Type
- Security Misconfiguration

### How to reproduce
- Navigate to the login page at `/#/login`
- Enter a malformed SQL injection to trigger an error
- Example injection in email field: `'`
- Or use: `' SELECT * FROM TABLE --`

### Flag
- dc7b5ec895d91a731fbad0bb236139dfd0b5b033
