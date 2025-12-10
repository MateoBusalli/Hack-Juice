### Technique used
- Enumeration
- URL exploration
- Null byte injection

### Tool used
- Web Browser
- Keyboard

### How to reproduce
- Navigate to `/ftp/` url
- Find the file `package.json.bak.bak`
- Bypass type download restriction by editing url: `/ftp/package.json.bak.bak%2500.md`
- `%2500` allows bypass (null byte)