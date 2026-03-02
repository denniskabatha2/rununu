# Rununu Electronics Africa

## Overview
E-commerce web application for selling curated mobile phones (Xiaomi, Samsung, Nothing, Nubia, Oppo). Built with HTML5/CSS3/JavaScript frontend and Python/Flask backend, PostgreSQL database, Stripe payment integration, and Replit Auth for user authentication.

## Architecture
- **Backend**: Python/Flask (app.py, routes.py, models.py)
- **Frontend**: HTML5/CSS3/JavaScript with Bootstrap 5
- **Database**: PostgreSQL via SQLAlchemy ORM
- **Auth**: Replit Auth (OAuth2 via flask-dance) in replit_auth.py
- **Payments**: Stripe (currency: KES - Kenyan Shillings)
- **Admin**: Flask-Admin with role-based access control (admin.py)

## Key Files
- `app.py` - Flask app initialization, DB setup, Stripe config
- `models.py` - SQLAlchemy models (User, Product, Order, CartItem, Address, etc.)
- `routes.py` - All API and page routes
- `replit_auth.py` - Replit OAuth2 authentication integration
- `admin.py` - Admin portal with role-based access
- `seed_data.py` - Database seeding with sample products
- `main.py` - Application entry point

## Templates Structure
- `templates/base.html` - Base layout with navbar/footer
- `templates/index.html` - Homepage
- `templates/products/` - Catalog, detail, compare pages
- `templates/checkout/` - Cart, checkout, confirmation pages
- `templates/user/` - Dashboard, order detail pages

## Currency
All prices are in **Kenyan Shillings (KES)**. Stripe integration uses 'kes' currency code.

## Features
- Product catalog with brand/price/5G filters
- Product comparison (up to 3 products)
- Shopping cart with quantity management
- 3-step secure checkout with Stripe payments
- User dashboard with order history
- Admin portal at /admin
- Inventory validation and stock management
- CSRF protection via Flask-WTF
