from flask import session, render_template, jsonify, request, redirect, url_for
from app import app, db
from replit_auth import require_login, make_replit_blueprint
from flask_login import current_user
from models import Product, ProductSpecification, Order, OrderItem, CartItem, Address, User
import os
import stripe
import uuid
from datetime import datetime

# Stripe configuration (from stripe integration)
stripe.api_key = os.environ.get('STRIPE_SECRET_KEY')

# Register Replit Auth blueprint
app.register_blueprint(make_replit_blueprint(), url_prefix="/auth")

# Make session permanent
@app.before_request
def make_session_permanent():
    session.permanent = True

# Home page
@app.route('/')
def index():
    featured_products = Product.query.filter_by(is_active=True).limit(8).all()
    return render_template('index.html', products=featured_products, user=current_user)

# Product catalog page
@app.route('/products')
def products():
    brand = request.args.get('brand', '')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    has_5g = request.args.get('5g', type=bool)
    
    query = Product.query.filter_by(is_active=True)
    
    if brand:
        query = query.filter_by(brand=brand)
    if min_price:
        query = query.filter(Product.price >= min_price)
    if max_price:
        query = query.filter(Product.price <= max_price)
    if has_5g:
        query = query.join(ProductSpecification).filter(ProductSpecification.has_5g == True)
    
    products_list = query.all()
    brands = ['Xiaomi', 'Samsung', 'Nothing', 'Nubia', 'Oppo']
    
    return render_template('products/catalog.html', products=products_list, brands=brands, user=current_user)

# Product detail page
@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('products/detail.html', product=product, user=current_user)

# Product comparison page
@app.route('/compare')
def compare_products():
    product_ids = request.args.getlist('ids', type=int)
    products_to_compare = []
    
    if product_ids and len(product_ids) <= 3:
        products_to_compare = Product.query.filter(Product.id.in_(product_ids)).all()
    
    return render_template('products/compare.html', products=products_to_compare, user=current_user)

# API: Get all products (for filtering)
@app.route('/api/products')
def api_products():
    brand = request.args.get('brand', '')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    has_5g = request.args.get('5g', '')
    ram = request.args.get('ram', '')
    storage = request.args.get('storage', '')
    
    query = Product.query.filter_by(is_active=True)
    
    if brand:
        query = query.filter_by(brand=brand)
    if min_price:
        query = query.filter(Product.price >= min_price)
    if max_price:
        query = query.filter(Product.price <= max_price)
    
    if has_5g or ram or storage:
        query = query.join(ProductSpecification)
        if has_5g == 'true':
            query = query.filter(ProductSpecification.has_5g == True)
        if ram:
            query = query.filter(ProductSpecification.ram.contains(ram))
        if storage:
            query = query.filter(ProductSpecification.storage.contains(storage))
    
    products_list = query.all()
    
    return jsonify([{
        'id': p.id,
        'brand': p.brand,
        'model': p.model,
        'price': p.price,
        'image_url': p.image_url,
        'stock': p.stock_quantity
    } for p in products_list])

# Shopping cart page
@app.route('/cart')
def cart():
    cart_items = []
    total = 0
    
    if current_user.is_authenticated:
        cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
        total = sum(item.product.price * item.quantity for item in cart_items)
    
    return render_template('checkout/cart.html', cart_items=cart_items, total=total, user=current_user)

# API: Add to cart
@app.route('/api/cart/add', methods=['POST'])
@require_login
def add_to_cart():
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    existing_item = CartItem.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()
    
    if existing_item:
        existing_item.quantity += quantity
    else:
        cart_item = CartItem(
            user_id=current_user.id,
            product_id=product_id,
            quantity=quantity
        )
        db.session.add(cart_item)
    
    db.session.commit()
    
    cart_count = CartItem.query.filter_by(user_id=current_user.id).count()
    
    return jsonify({'success': True, 'cart_count': cart_count})

# API: Update cart item
@app.route('/api/cart/update/<int:item_id>', methods=['PUT'])
@require_login
def update_cart_item(item_id):
    data = request.get_json()
    quantity = data.get('quantity', 1)
    
    cart_item = CartItem.query.filter_by(id=item_id, user_id=current_user.id).first_or_404()
    
    if quantity > 0:
        cart_item.quantity = quantity
    else:
        db.session.delete(cart_item)
    
    db.session.commit()
    
    return jsonify({'success': True})

# API: Remove from cart
@app.route('/api/cart/remove/<int:item_id>', methods=['DELETE'])
@require_login
def remove_from_cart(item_id):
    cart_item = CartItem.query.filter_by(id=item_id, user_id=current_user.id).first_or_404()
    db.session.delete(cart_item)
    db.session.commit()
    
    return jsonify({'success': True})

# API: Get cart count
@app.route('/api/cart/count')
def cart_count():
    if current_user.is_authenticated:
        count = CartItem.query.filter_by(user_id=current_user.id).count()
        return jsonify({'count': count})
    return jsonify({'count': 0})

# Checkout page
@app.route('/checkout')
def checkout():
    if not current_user.is_authenticated:
        return redirect(url_for('guest_checkout'))
    
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    
    if not cart_items:
        return redirect(url_for('cart'))
    
    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    shipping = 500.00
    tax = subtotal * 0.08
    total = subtotal + shipping + tax
    
    addresses = Address.query.filter_by(user_id=current_user.id).all()
    
    return render_template('checkout/checkout.html', 
                         cart_items=cart_items,
                         subtotal=subtotal,
                         shipping=shipping,
                         tax=tax,
                         total=total,
                         addresses=addresses,
                         user=current_user,
                         stripe_public_key=os.environ.get('STRIPE_PUBLISHABLE_KEY'))

# Guest checkout page
@app.route('/checkout/guest')
def guest_checkout():
    return render_template('checkout/guest_checkout.html', user=current_user)

# API: Create payment intent
@app.route('/api/create-payment-intent', methods=['POST'])
def create_payment_intent():
    try:
        if not stripe.api_key:
            return jsonify({'error': 'Payment processing not configured. Please contact support.'}), 503
        
        data = request.get_json()
        # KES uses cents as smallest unit (100 cents = 1 shilling)
        # Convert to integer cents for Stripe
        amount_kes = float(data.get('amount'))
        amount_cents = int(round(amount_kes * 100))
        
        intent = stripe.PaymentIntent.create(
            amount=amount_cents,
            currency='kes',
            metadata={'integration_check': 'accept_a_payment'}
        )
        
        return jsonify({'clientSecret': intent.client_secret})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# API: Complete order
@app.route('/api/order/complete', methods=['POST'])
def complete_order():
    try:
        data = request.get_json()
        payment_intent_id = data.get('payment_intent_id')
        shipping_info = data.get('shipping_info')
        
        order_number = f"ORD-{uuid.uuid4().hex[:12].upper()}"
        
        if current_user.is_authenticated:
            cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
            user_id = current_user.id
            guest_email = None
            guest_name = None
        else:
            return jsonify({'error': 'User not authenticated'}), 401
        
        # Validate stock availability
        for cart_item in cart_items:
            if cart_item.product.stock_quantity < cart_item.quantity:
                return jsonify({
                    'error': f'{cart_item.product.model} is out of stock. Available: {cart_item.product.stock_quantity}'
                }), 400
        
        subtotal = sum(item.product.price * item.quantity for item in cart_items)
        shipping = 500.00
        tax = subtotal * 0.08
        total = subtotal + shipping + tax
        
        order = Order(
            user_id=user_id,
            guest_email=guest_email,
            guest_name=guest_name,
            order_number=order_number,
            subtotal=subtotal,
            shipping_cost=shipping,
            tax=tax,
            total=total,
            shipping_name=shipping_info.get('name'),
            shipping_street=shipping_info.get('street'),
            shipping_city=shipping_info.get('city'),
            shipping_state=shipping_info.get('state'),
            shipping_zip=shipping_info.get('zip'),
            shipping_country=shipping_info.get('country', 'USA'),
            shipping_phone=shipping_info.get('phone'),
            payment_intent_id=payment_intent_id,
            payment_status='paid',
            status='processing'
        )
        
        db.session.add(order)
        
        for cart_item in cart_items:
            order_item = OrderItem(
                order=order,
                product_id=cart_item.product_id,
                quantity=cart_item.quantity,
                price_at_purchase=cart_item.product.price
            )
            db.session.add(order_item)
            
            product = cart_item.product
            product.stock_quantity -= cart_item.quantity
        
        CartItem.query.filter_by(user_id=user_id).delete()
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'order_number': order_number,
            'order_id': order.id
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Order confirmation page
@app.route('/order/confirmation/<int:order_id>')
@require_login
def order_confirmation(order_id):
    order = Order.query.filter_by(id=order_id, user_id=current_user.id).first_or_404()
    return render_template('checkout/confirmation.html', order=order, user=current_user)

# User dashboard
@app.route('/dashboard')
@require_login
def dashboard():
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    addresses = Address.query.filter_by(user_id=current_user.id).all()
    
    return render_template('user/dashboard.html', orders=orders, addresses=addresses, user=current_user)

# Order detail page
@app.route('/order/<int:order_id>')
@require_login
def order_detail(order_id):
    order = Order.query.filter_by(id=order_id, user_id=current_user.id).first_or_404()
    return render_template('user/order_detail.html', order=order, user=current_user)

# API: Save address
@app.route('/api/address/save', methods=['POST'])
@require_login
def save_address():
    data = request.get_json()
    
    if data.get('is_default'):
        Address.query.filter_by(user_id=current_user.id).update({'is_default': False})
    
    address = Address(
        user_id=current_user.id,
        address_type=data.get('type', 'shipping'),
        name=data.get('name'),
        street=data.get('street'),
        city=data.get('city'),
        state=data.get('state'),
        zip_code=data.get('zip'),
        country=data.get('country', 'USA'),
        phone=data.get('phone'),
        is_default=data.get('is_default', False)
    )
    
    db.session.add(address)
    db.session.commit()
    
    return jsonify({'success': True, 'address_id': address.id})

# Why buy from us page
@app.route('/why-buy-from-us')
def why_buy_from_us():
    return render_template('why_buy.html', user=current_user)

# About page
@app.route('/about')
def about():
    return render_template('about.html', user=current_user)

# Contact page
@app.route('/contact')
def contact():
    return render_template('contact.html', user=current_user)

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html', user=current_user), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html', user=current_user), 500
