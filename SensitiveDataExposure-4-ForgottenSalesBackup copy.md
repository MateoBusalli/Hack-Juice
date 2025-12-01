### Technique used
- Enumeration
- URL exploration
- Null byte injection

### Tool used
- Web Browser
- Keyboard

### How to reproduce
- Go to `/ftp/` url
- Find the file `coupons_2013.md.bak`
- Bypass type download restriction by editing url: `/#/ftp/coupons_2013.md.bak%2500.md`
- `%2500` allows bypass (null byte)

### Flag
- 