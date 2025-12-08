### Technique used
- OSINT
- GitHub Source Code analysis

### Tool used
- Web Browser
- GitHub

### Attack Type
- Sensitive Data Exposure

### How to reproduce
- Search the OWASP Juice Shop GitHub repository: `https://github.com/juice-shop/juice-shop`
- Go to the file `routes/verify.ts`
- Look for the `leakedApiKeyChallenge()` by using ctrl+f and searching `leak`
- Find the API key: `6PPi37DBxP4lDwlriuaxP15HaDJpsUXY5TspVmie`
- Submit a feedback containing the API key: `6PPi37DBxP4lDwlriuaxP15HaDJpsUXY5TspVmie`

### Flag
-
