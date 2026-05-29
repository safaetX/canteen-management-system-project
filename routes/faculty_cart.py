from flask import Blueprint, render_template, redirect, session, flash, request
from flask_login import login_required, current_user
from extensions import db
from models.models import (
    MenuItem, Order, OrderItem,
    FacultyProfile, Invoice, SystemConfig
)
from datetime import datetime

faculty_cart = Blueprint('faculty_cart', __name__, url_prefix='/faculty')


# -------------------------
# ADD TO CART
# -------------------------
@faculty_cart.route('/add/<int:item_id>')
@login_required
def add_to_cart(item_id):
    cart = session.get('faculty_cart', {})
    cart[str(item_id)] = cart.get(str(item_id), 0) + 1
    session['faculty_cart'] = cart

    flash("Item added to cart")
    return redirect('/faculty/')


# -------------------------
# VIEW CART
# -------------------------
@faculty_cart.route('/cart')
@login_required
def view_cart():
    cart = session.get('faculty_cart', {})
    items = []
    total = 0

    for item_id, qty in cart.items():
        item = MenuItem.query.get(int(item_id))
        if item:
            subtotal = item.price * qty
            total += subtotal
            items.append((item, qty, subtotal))

    profile = FacultyProfile.query.filter_by(
        user_id=current_user.id
    ).first()

    config = SystemConfig.query.first()

    return render_template(
        'cart_faculty.html',
        items=items,
        total=total,
        balance=current_user.wallet_balance,
        profile=profile,
        ordering_open=config.ordering_open if config else True
    )


# -------------------------
# MODIFY CART
# -------------------------
@faculty_cart.route('/cart/increase/<int:item_id>')
@login_required
def increase(item_id):
    cart = session.get('faculty_cart', {})
    if str(item_id) in cart:
        cart[str(item_id)] += 1
    session['faculty_cart'] = cart
    return redirect('/faculty/cart')


@faculty_cart.route('/cart/decrease/<int:item_id>')
@login_required
def decrease(item_id):
    cart = session.get('faculty_cart', {})
    if str(item_id) in cart:
        if cart[str(item_id)] > 1:
            cart[str(item_id)] -= 1
        else:
            cart.pop(str(item_id))
    session['faculty_cart'] = cart
    return redirect('/faculty/cart')


@faculty_cart.route('/cart/remove/<int:item_id>')
@login_required
def remove(item_id):
    cart = session.get('faculty_cart', {})
    cart.pop(str(item_id), None)
    session['faculty_cart'] = cart
    return redirect('/faculty/cart')


# -------------------------
# CHECKOUT (FACULTY)
# -------------------------
@faculty_cart.route('/cart/checkout', methods=['POST'])
@login_required
def checkout():
    config = SystemConfig.query.first()
    if config and not config.ordering_open:
        flash("Ordering is currently closed")
        return redirect('/faculty/')

    cart = session.get('faculty_cart', {})
    if not cart:
        flash("Cart is empty")
        return redirect('/faculty/')

    billing_mode = request.form.get('billing_mode')
    location = request.form.get('location')

    total = 0
    ordered_items = []

    for item_id, qty in cart.items():
        item = MenuItem.query.get(int(item_id))
        if item:
            total += item.price * qty
            ordered_items.append((item, qty))

    # Wallet handling
    if billing_mode == 'wallet':
        if current_user.wallet_balance < total:
            flash("Insufficient wallet balance")
            return redirect('/faculty/cart')
        current_user.wallet_balance -= total

    # ✅ CREATE ORDER CORRECTLY (CRITICAL FIX)
    order = Order(
        user_id=current_user.id,
        total_price=total,
        priority=True,            # faculty priority
        status='WAITING',         # MUST be WAITING for queue
        delivery_location=location
    )

    db.session.add(order)
    db.session.flush()

    for item, qty in ordered_items:
        for _ in range(qty):
            db.session.add(OrderItem(
                order_id=order.id,
                item_name=item.name,
                price=item.price
            ))

    # Monthly billing
    if billing_mode == 'monthly':
        month = datetime.now().strftime('%Y-%m')
        invoice = Invoice.query.filter_by(
            faculty_user_id=current_user.id,
            month=month
        ).first()

        if not invoice:
            invoice = Invoice(
                faculty_user_id=current_user.id,
                month=month,
                total_amount=0.0
            )
            db.session.add(invoice)

        invoice.total_amount += total

    db.session.commit()
    session.pop('faculty_cart', None)

    flash(f"Order placed successfully! Token No: {order.id}")
    return redirect('/faculty/')
