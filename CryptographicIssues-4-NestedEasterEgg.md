### Technique used
- Cryptographic analysis
- Base64 decoding
- ROT13 cipher decoding

### Tool used
- Web Browser
- Command line (base64, tr)
- Keyboard

### How to reproduce
- Find the encoded string: `L2d1ci9xcmlmL25lci9mYi9zaGFhbC9ndXJsL3V2cS9uYS9ybmZncmUvcnR0L2p2Z3V2YS9ndXIvcm5mZ3JlL3J0dA==` located in `/ftp/eastere.gg` (see Broken Access Control-4-EasterEgg to download it)
- Decode from Base64 using `echo` + `base64 -d`
  Result: `/gur/qrif/ner/fb/shaal/gurl/uvq/na/rnfgre/rtt/jvguva/gur/rnfgre/rtt`
- Decode from ROT13 using `echo` + `tr 'A-Za-z' 'N-ZA-Mn-za-m'`
  Result: `/the/devs/are/so/funny/they/hid/an/easter/egg/within/the/easter/egg`
- Navigate to the decoded path

### Flag    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

- 
