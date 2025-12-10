### Technique used
- Enumeration
- URL exploration
- Null byte injection

### Tool used
- Web Browser
- Keyboard

### How to reproduce
- Navigate to `/ftp/` url
- Navigate to `eastere.gg`
- Bypass type download restriction by editing url and doing a null byte injection: `/#/ftp/package.json.bak.bak%2500.md`
- `%2500` allows bypass (null byte)

### Note
- Got it while doing the Easter Egg challenge.