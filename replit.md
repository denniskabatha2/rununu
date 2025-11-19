# PhoneSeek E-Commerce Platform

## Overview
PhoneSeek is a high-end, secure, and user-trust-focused e-commerce web application for selling curated mobile phones. The platform emphasizes fast checkout (3-step process), transparent pricing in Kenyan Shillings, security features, and comprehensive product specifications with comparison tools.

## Technology Stack
- **Frontend**: HTML5, CSS3, JavaScript (Bootstrap 5, Bootstrap Icons)
- **Backend**: Python/Flask
- **Database**: PostgreSQL
- **Payment Processing**: Stripe (configured for KES currency)
- **Authentication**: Replit Auth (Google, GitHub, Email/Password)

## Recent Changes (November 19, 2025)

### Currency Conversion to Kenyan Shillings (KES)
- All prices converted from USD to KES (exchange rate: 1 USD ≈ 129 KES)
- Updated product seed data with KES pricing
- Modified all templates to display "KES" with comma-formatted numbers
- Updated Stripe PaymentIntent currency to 'kes'
- Shipping cost changed to KES 500
- Updated JavaScript price range filter (0 to KES 200,000)

### Authentication Fix
- Fixed 404 error when adding products to cart
- Updated `require_login` decorator to redirect to correct OAuth route
- Changed redirect from non-existent `replit_auth.login` to `replit_auth.replit_auth`

### Admin Access Control Enhancement
- First registered user automatically becomes admin
- Additional admins can be configured via `ADMIN_EMAILS` environment variable
- Improved security with proper role-based access control

### Inventory Management
- Added stock validation before order completion
- Prevents overselling with real-time inventory checks
- Clear error messages when products are out of stock

## Project Structure
```
.
├── app.py                  # Flask application setup
├── main.py                 # Application entry point
├── models.py               # Database models
├── routes.py               # Application routes
├── replit_auth.py          # Authentication logic
├── admin.py                # Admin portal configuration
├── seed_data.py            # Database seeding script
├── templates/              # Jinja2 templates
│   ├── base.html
│   ├── index.html
│   ├── products/
│   ├── checkout/
│   └── user/
└── static/                 # Static assets
    ├── css/
    └── js/
```

## Database Models
- **Product**: Mobile phone products with pricing and inventory
- **ProductSpecification**: Detailed phone specifications
- **User**: Customer accounts (via Replit Auth)
- **Order**: Purchase orders with status tracking
- **OrderItem**: Individual items in orders
- **CartItem**: Shopping cart items
- **Address**: Saved shipping/billing addresses
- **OAuth**: OAuth token storage

## Key Features
1. **Product Catalog**: Browse 8 curated phones (Xiaomi, Samsung, Nothing, Nubia, Oppo)
2. **Product Comparison**: Side-by-side specification comparison
3. **Shopping Cart**: Add/remove items, update quantities
4. **Secure Checkout**: 3-step process with Stripe integration
5. **User Dashboard**: View orders, manage addresses, profile
6. **Admin Portal**: Manage products, orders, users at `/admin`
7. **Replit Auth**: Seamless authentication with multiple providers
8. **CSRF Protection**: Secure forms with Flask-WTF

## Environment Variables
- `DATABASE_URL`: PostgreSQL connection string (auto-configured)
- `STRIPE_SECRET_KEY`: Stripe API secret key
- `STRIPE_PUBLISHABLE_KEY`: Stripe API publishable key
- `SESSION_SECRET`: Flask session secret
- `ADMIN_EMAILS`: Comma-separated list of admin emails
- `REPL_ID`: Replit project ID (auto-configured)

## Current Product Catalog (KES Pricing)
1. Xiaomi 14 Pro - KES 116,099
2. Samsung Galaxy S24 Ultra - KES 154,799
3. Nothing Phone (2) - KES 77,399
4. Nubia RedMagic 9 Pro - KES 103,199
5. Oppo Find X7 Ultra - KES 122,549
6. Xiaomi Redmi Note 13 Pro - KES 45,149
7. Samsung Galaxy A54 5G - KES 58,049
8. Oppo Reno 11 5G - KES 64,499

## Security Features
- CSRF protection on all forms
- Password hashing with Argon2
- Secure session management
- HTTPS enforcement (production)
- Input validation and sanitization
- Secure payment processing via Stripe
- OAuth2 with PKCE for authentication

## Development Status
✅ Complete Flask application structure
✅ Database models and relationships
✅ Replit Auth integration
✅ Stripe payment integration (KES currency)
✅ Admin portal with role-based access
✅ All templates created and styled
✅ Product catalog with filtering
✅ Shopping cart functionality
✅ Checkout process
✅ User dashboard
✅ Currency conversion to KES
✅ Authentication redirect fix
✅ Inventory validation

## Known Issues
None currently - all major functionality working as expected.

## Next Steps / Future Enhancements
- Add product reviews and ratings
- Implement email notifications for orders
- Add more payment methods (M-Pesa integration)
- Enhance product search functionality
- Add wishlist feature
- Implement order tracking
- Add promotional codes/discounts
