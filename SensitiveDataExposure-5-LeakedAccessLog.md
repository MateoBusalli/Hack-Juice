### Technique used
- Dorking
- OSINT
- Bruteforce

### Tool used
- Web Browser
- URL Decoder

### Attack Type
- Sensitive Data Exposure

### How to reproduce
- Search on the web using dorking command: `intext:"access log" juice shop site:stackoverflow.com`
- Since Stackoverflow is the most used place to ask dev question, it's likely to be where a leak would be
- One of the post talks about `access logs`: `https://stackoverflow.com/questions/57061271/less-verbose-access-logs-using-expressjs-morgan`
- In the post there's a link to a pastebin: `https://pastebin.com/4U1V1UjU`
- In this pastebin we can see a reset password line with current password being `0Y8rMnww$*9VFYE%C2%A759-!Fg1L6t&6lB`
- However the password is url encoded
- Decode it using an url decoder: `0Y8rMnww$*9VFYE§59-!Fg1L6t&6lB`
- In previous challenge we had access to all registered emails (see Injection-4-UserCredentials or head to `/administration/` while in admin account)
- Bruteforce the email with the password found
    - Email: `J12934@juice-sh.op`
    - Password: `0Y8rMnww$*9VFYE§59-!Fg1L6t&6lB`
### Flag
- 