### Technique used
- SQL Injection

### Tool used
- Web Browser
- Keyboard

### Attack Type
- Broken Authentication

### How to reproduce
- Use the credentials list retrieved from Injection-4-UserCredentials
- In login page at `/#/login` perform an sql injection in the email field
- Injection: `chris.pike@juice-sh.op'--`

### Flag
- 