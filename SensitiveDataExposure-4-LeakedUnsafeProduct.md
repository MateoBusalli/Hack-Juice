### Technique used
- SQL Injection
- Union SQL injection

### Tool used
- Web Browser
- Google
- Keyboard

### Attack Type
- Injection
- Sensitive Data Exposure

### How to reproduce
- From Injection-3-DatabaseSchema challenge we got access to all shop products including the deleted ones
- Url: `https://ctf.juice.cyber.epitest.eu/rest/products/search?q=')) UNION SELECT '1', '2', '3', '4', '5', '6', '7', '8', '9' FROM sqlite_master--`
- By looking at products where `deletedAt` is not null we can find a product named `Rippertuer Special Juice` with id `11` and the description saying `This item has been made unavailable because of lack of safety standards.`
- We don't have the full list of ingredients so we google it
- Searching for `Rippertuer Special Juice ingredients` leads to a pastebin on `https://pastebin.com/90dUgd7s` where the full list of ingredients is shared
- In the `Hueteroneel` ingredient description it's written `this coupled with Eurogium Edule was sometimes found fatal`
- `Hueteroneel`and `Eurogium Edule` are the unsafe ingredients

### Flag
- 