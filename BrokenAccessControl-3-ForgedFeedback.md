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
- Navigate to the Customer Feedback page at `https://ctf.juice.cyber.epitest.eu/#/contact`
- Open F12
- Fill out the feedback form normally and submit
- In Network tab, find the POST request to `/api/Feedbacks/`
- Observe the request payload contains a `UserId` field
- Right-click the request and select "Copy as fetch"
- Open the console tab in F12
- Paste the fetch command and modify the `UserId` to a different user's id
- Modified payload:
  ```javascript
  "body": JSON.stringify({
    "captchaId": 1,
    "captcha": "6",
    "comment": "***in@juice-sh.op",
    "rating": 5,
    "UserId": 1
  })
  ```
- Execute the modified fetch command
- Feedback is posted as another user

### Flag
- 42adbd9f05c05cc0beecb455fa12e9e36a7fb1389
