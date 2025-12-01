### Technique used
- SQL Injection
- Authentication bypass

### Tool used
- Web Browser
- Keyboard

### Attack Type
- Injection

### How to reproduce
- Navigate to the login page at `/#/login`
- In the email field, enter: `bender@juice-sh.op'--`
- The single quote `'` breaks out of the SQL string
- Everything after `--` will be ignored (treated as SQL comment)
- Enter any password (ignored)

### Flag
- 
