from flask_login import UserMixin
from extensions import db
from datetime import datetime

# --------------------
# USER
# --------------------
class User(UserMixin, db.Model):
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    name = db.Column(db.String(100), nullable=False)
    university_id = db.Column(db.String(30), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), nullable=False)

    role = db.Column(db.String(20), nullable=False)
    wallet_balance = db.Column(db.Float, default=0.0)

# --------------------
# MENU
# --------------------
class MenuItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    available = db.Column(db.Boolean, default=True)

# --------------------
# ORDERS
# --------------------
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    total_price = db.Column(db.Float, nullable=False)

    priority = db.Column(db.Boolean, default=False)
    status = db.Column(db.String(20), default='WAITING')  
    delivery_location = db.Column(db.String(100))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    served_at = db.Column(db.DateTime, nullable=True)   # ⭐ NEW

class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, nullable=False)
    item_name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)

# --------------------
# FACULTY
# --------------------
class FacultyProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, unique=True, nullable=False)
    billing_mode = db.Column(db.String(20), default='monthly')
    default_room = db.Column(db.String(50), default='Pickup')

class Invoice(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    faculty_user_id = db.Column(db.Integer, nullable=False)
    month = db.Column(db.String(20), nullable=False)
    total_amount = db.Column(db.Float, default=0.0)
    paid = db.Column(db.Boolean, default=False)

class SystemConfig(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ordering_open = db.Column(db.Boolean, default=True)
