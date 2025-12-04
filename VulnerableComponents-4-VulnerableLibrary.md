### Technique used
- URL exploration
- OSINT

### Tool used
- Web Browser
- Google
- Kate

### Attack Type
- Vulnerable Components

### How to reproduce
- Get to `/ftp/`
- Using poison null byte challenge, access `eastere.gg/#/ftp/package.json.bak.bak%2500.md`
- In the file go to the dependencies section
- See that it uses `sanitize-html` version `1.4.2`
- Google `sanitize-html 1.4.2 vulnerability`
- Confirmation of vulnerability on `https://security.snyk.io/package/npm/sanitize-html/1.4.2`

### Flag
- 