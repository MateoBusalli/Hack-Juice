### Technique used
- URL exploration
- Code exploration
- Z85 encoding/decoding

### Tool used
- Web Browser
- Web console
- Z85 Decoder-Encoder (https://cryptii.com/pipes/z85-encoder)

### How to reproduce
- In `package.json.bak` (in /ftp/), we know that the app is using `Z85` encoding
- We got several coupon codes from `coupon_2013.md.bak` (in /ftp/)
- When decoding them they appears to be date and discount value (e.g. `JUL13-10`)
- Replace it by `DEC25-80` (current date)
- Encode it back using Z85 encoder
- Use the new coupon code when buying something
- Coupon is applied

### Flag
- 