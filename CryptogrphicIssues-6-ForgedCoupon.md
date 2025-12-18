## methodology

### Steps followed
1. Access `/ftp/` directory and download `package.json.bak`
2. Identify Z85 encoding library in dependencies
3. Download `coupon_2013.md.bak` from `/ftp/` directory
4. Extract sample coupon codes from backup file
5. Decode sample coupons using Z85 decoder (https://cryptii.com/pipes/z85-encoder)
6. Identify pattern: coupons encode date and discount (e.g., `JUL13-10` = July 2013, 10% off)
7. Forge new coupon code for current date: `DEC25-80` (December 2025, 80% discount)
8. Encode forged coupon using Z85 encoder
9. Apply forged coupon code during checkout
10. Successfully receive unauthorized 80% discount

### Techniques used
- **Code exploration**
- **URL exploration**
- **Cryptographic analysis**
- **Coupon forgery**
- **Encoding manipulation**

### Tools used
- Web Browser
- Web console
- Z85 Decoder-Encoder (https://cryptii.com/pipes/z85-encoder)
- Text editor

## vulnerabilities

### Vulnerability type
- **Cryptographic Issues**
- **Insufficient Verification**
- **Improper Validation**

### Affected components
- Coupon validation system
- Discount code processing
- E-commerce checkout flow
- Z85 encoding implementation

### Severity level
- **$$\color{#FFB302}{\text{High}}$$**: Enables unlimited fraudulent discounts causing direct financial loss

## risks

### Business impact
- **Revenue loss**: Attackers can create unlimited high-value discount coupons
- **Business disruption**: Mass exploitation could bankrupt the business
- **Competitive damage**: Leaked technique could be shared widely
- **Inventory loss**: Products sold at fraction of cost
- **Abuse at scale**: Automated exploitation for resale operations

## actions

### Risk mitigation strategies
- Implement server side coupon validation with digital signatures
- Use database backed coupon system with unique, non-guessable codes
- Implement rate limiting on coupon usage
- Monitor for unusual discount patterns

### Remediation fixes
- Replace encoding with signed tokens
- Store valid coupons server-side with unique IDs
- Check expiration dates server side
- Server side validation of maximum discount percentage
- Mark coupons as used after redemption
- Restrict coupons per user/session
- Log all coupon usage with user ID and timestamp

### Best security practices
- Never use encoding for security-critical data
- Implement server side validation for all business logic
- Store coupons in secure database with proper access controls
- Implement rate limiting and abuse detection
- Regular security audits of payment and discount systems
- Implement fraud detection and monitoring systems