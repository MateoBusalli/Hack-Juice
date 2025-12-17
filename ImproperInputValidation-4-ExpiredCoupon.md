## methodology

### Steps followed
1. Open browser DevTools and access `main.js` file
2. Search for keyword "discount" using Ctrl+F
3. Identify multiple references to expired coupon codes
4. Analyze coupon code `WMNSDY2022`
5. Research WMNSDY acronym (Women's Day)
6. Verify Women's Day date: March 8th
7. Confirm coupon validity dates on JuiceShop social media
8. Change system date to March 8, 2022
9. Add items to cart
10. Apply expired coupon `WMNSDY2022` at checkout
11. Successfully redeem expired coupon due to client side validation only

### Techniques used
- **Code exploration**
- **OSINT**
- **Client side manipulation**
- **Time-based bypass**

### Tools used
- Web Browser
- Browser DevTools (Sources tab)
- System date/time settings

## vulnerabilities

### Vulnerability type
- **Improper Input Validation**
- **Client-Side Security**
- **Time and State**

### Affected components
- Coupon validation system
- Date/time validation logic
- Client-side business logic
- E-commerce checkout process

### Severity level
- **$$\color{#FCE83A}{\text{Medium}}$$**: Allows use of expired coupons causing unauthorized discounts

## risks

### Business impact
- **Revenue loss**: Customers can use expired promotional codes indefinitely
- **Competitive disadvantage**: Customers sharing exploit method with others
- **Pricing integrity**: Loss of control over promotional pricing
- **Audit issues**: Financial records show unexplained discounts

## actions

### Risk mitigation strategies
- Implement server side validation for all business logic
- Validate coupon expiration dates on backend
- Use server timestamps instead of client timestamps
- Implement database backed coupon management
- Monitor coupon usage patterns for anomalies

### Remediation fixes
- Validate all coupons on backend before applying
- Use server time
- Store coupon validity in database
- Check expiration in API endpoint before applying discount
- Delete coupon validation from client JavaScript
- Use time limited JWT tokens for coupons

### Best security practices
- Never implement business logic validation solely on client-side
- Always use server side timestamps for time sensitive operations
- Client side validation only for UX, never for security
- Regular security audits of payment and checkout systems
- Implement comprehensive logging of all coupon usage
- Monitor and alert on unusual discount patterns