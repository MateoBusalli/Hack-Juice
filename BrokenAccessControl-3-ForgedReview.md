### Technique used
- Parameter Manipulation
- Broken Access Control
- User ID Spoofing

### Tool used
- Web Browser
- Browser DevTools (Network tab, Console)

### Attack Type
- Broken Access Control

### How to reproduce
- Navigate to a product page at `https://ctf.juice.cyber.epitest.eu/#/search`
- Select a product and scroll down to reviews section
- Open F12
- Write a review normally and submit
- In Network tab, find the PUT request to `/rest/products/24/reviews`
- Right-click the request and select "Copy as fetch"
- Open the console tab in F12
- Paste the fetch command and modify the body to add `UserId` field
- Modified payload:
  ```javascript
  "body": "{\"message\":\"dsdssd\",\"author\":\"chris.pike@juice-sh.op\",\"UserId\":1}"
  ```
- Change method from GET to PUT if needed
- Execute the modified fetch command
- Review is posted as another user

### Flag
- 103e0697fdee858e0fd4f26959a9c2bd02d24f4b
