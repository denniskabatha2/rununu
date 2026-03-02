from flask_admin import Admin, AdminIndexView
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user
from flask import redirect, url_for
from app import app, db
from models import Product, ProductSpecification, Order, OrderItem, User, Address
import os

# Admin email list (set ADMIN_EMAILS environment variable with comma-separated emails)
ADMIN_EMAILS = os.environ.get('ADMIN_EMAILS', '').split(',')

def is_admin():
    if not current_user.is_authenticated:
        return False
    # For MVP: first authenticated user or users with email in ADMIN_EMAILS list
    user_count = User.query.count()
    if user_count == 1:
        return True
    return current_user.email in ADMIN_EMAILS if current_user.email else False

class SecureModelView(ModelView):
    def is_accessible(self):
        return is_admin()
    
    def inaccessible_callback(self, name, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for('replit_auth.login'))
        return redirect(url_for('index'))

class SecureAdminIndexView(AdminIndexView):
    def is_accessible(self):
        return is_admin()
    
    def inaccessible_callback(self, name, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for('replit_auth.login'))
        return redirect(url_for('index'))

admin = Admin(app, name='Rununu Electronics Africa Admin', index_view=SecureAdminIndexView())

admin.add_view(SecureModelView(Product, db.session))
admin.add_view(SecureModelView(ProductSpecification, db.session))
admin.add_view(SecureModelView(Order, db.session))
admin.add_view(SecureModelView(OrderItem, db.session))
admin.add_view(SecureModelView(User, db.session))
admin.add_view(SecureModelView(Address, db.session))
