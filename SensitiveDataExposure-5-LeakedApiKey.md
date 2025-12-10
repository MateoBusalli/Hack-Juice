### Technique used
- OSINT
- GitHub Source Code analysis

### Tool used
- Web Browser
- GitHub

### Attack Type
- Sensitive Data Exposure

### How to reproduce
- Navigate to OWASP Juice Shop social media (e.g., Twitter, Facebook) and find a post that seems automated.
- Notice that the post contains a link to a GitHub repository (`https://github.com/juice-shop/juice-shop/releases/tag/v18.0.0`)
- On the V18.0.0 release page, compare it with the previous release (V17.9.1) by clicking on "Compare changes" link and check changed files.
- Look for the `leakedApiKeyChallenge()` by using ctrl+f and searching `leak`
- Find the API key: `6PPi37DBxP4lDwlriuaxP15HaDJpsUXY5TspVmie`
- Submit a feedback containing the API key: `6PPi37DBxP4lDwlriuaxP15HaDJpsUXY5TspVmie`
