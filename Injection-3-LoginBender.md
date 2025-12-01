### Technique used
- SQL Injection

### Tool used
- Web Browser
- Keyboard

### Attack Type
- Injection

### How to reproduce
- Navigate to the login page at `/#/login`
- In the email field, enter: `bjoern@juice-sh.op '--`
- Everything after `--` will be ignored (treated as comment)
- Enter any password (ignored)

### Flag
- 
