### Technique used
- URL Exploration
- Brute Force
- OSINT

### Tool used
- Web Browser
- JohnTheRipper
- Keepass2John
- Python
- Kate
- Keepass XC

### Attack Type
- Security Misconfiguration

### How to reproduce
- Go to `/ftp/`
- Download `incident-support.kdbx`
- Use `keepass2john` to convert the KeePass database to a hash format compatible with JohnTheRipper
- Command: `keepass2john incident-support.kdbx > keepasshash.txt`
- In main.js look for `support`using ctrl+f
- We find `!this.newPasswordControl.value.match(/(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{12,30}/)` which indicates the password policy
- Based on the regex, we can deduce that the password must contain at least one lowercase letter, one uppercase letter, one digit, one special character, and be between 12 to 30 characters long.
- Create and run a Python script to generate a wordlist based on the password policy and obvious logic first such as `support` being the first part of the password (see `regex_wordlist.py` and `password.txt`)
- Use JohnTheRipper to perform a brute-force attack on the hash file using the generated wordlist
- Command: `john --wordlist=password.txt keepasshash.txt`
- JohnTheRipper will find the password `Support2022!`
- Open `incident-support.kdbx` with KeePassXC using the cracked password `Support2022!`
- On username `support@juice-sh.op` reveal the password `J6aVjTgOpRs@?5l!Zkq2AYnCE@RF$P`
- Login to `/login` with the credentials:
  - Email: `support@juice-sh.op`
  - Password: `J6aVjTgOpRs@?5l!Zkq2AYnCE@RF$P`

### Flag
- 
