### Technique used
- SQL Injection
- OSINT
- Two-Factor Authentication bypass

### Tool used
- Web Browser
- TOTP authenticator app
- 

### Attack Type
- Broken Authentication

### How to reproduce
- We got access to user credentials in a previous challenge (see Injection-4-UserCredentials)
- We find that wurstbrot TOTP is `IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH`
- Add this TOTP to a TOTP authenticator app
- Log in to wurstbrot account using a SQL injection and enter the 2FA code from the authenticator app