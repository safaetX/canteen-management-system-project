from flask import Blueprint, render_template, redirect, session, flash
from flask_login import login_required, current_user
from extensions import db
from models.models import MenuItem, Order, OrderItem, SystemConfig

user_cart = Blueprint('user_cart', __name__, url_prefix='/user')


# -------------------------
# ADD TO CART
# -------------------------
@user_cart.route('/add/<int:item_id>')
@login_required
def add_to_cart(item_id):
    cart = session.get('user_cart', {})
    cart[str(item_id)] = cart.get(str(item_id), 0) + 1
    session['user_cart'] = cart

    flash("Item added to cart")
    return redirect('/user/')


# -------------------------
# VIEW CART
# -------------------------
@user_cart.route('/cart')
@login_required
def view_cart():
    cart = session.get('user_cart', {})
    items = []
    total = 0

    for item_id, qty in cart.items():
        item = MenuItem.query.get(int(item_id))
        if item:
            subtotal = item.price * qty
            total += subtotal
            items.append((item, qty, subtotal))

    config = SystemConfig.query.first()

    return render_template(
        'cart_user.html',
        items=items,
        total=total,
        balance=current_user.wallet_balance,
        ordering_open=config.ordering_open if config else True
    )


# -------------------------
# MODIFY CART
# -------------------------
@user_cart.route('/cart/increase/<int:item_id>')
@login_required
def increase(item_id):
    cart = session.get('user_cart', {})
    if str(item_id) in cart:
        cart[str(item_id)] += 1
    session['user_cart'] = cart
    return redirect('/user/cart')


@user_cart.route('/cart/decrease/<int:item_id>')
@login_required
def decrease(item_id):
    cart = session.get('user_cart', {})
    if str(item_id) in cart:
        if cart[str(item_id)] > 1:
            cart[str(item_id)] -= 1
        else:
            cart.pop(str(item_id))
    session['user_cart'] = cart
    return redirect('/user/cart')


@user_cart.route('/cart/remove/<int:item_id>')
@login_required
def remove(item_id):
    cart = session.get('user_cart', {})
    cart.pop(str(item_id), None)
    session['user_cart'] = cart
    return redirect('/user/cart')


# -------------------------
# CHECKOUT
# -------------------------
@user_cart.route('/cart/checkout', methods=['POST'])
@login_required
def checkout():
    config = SystemConfig.query.first()
    if config and not config.ordering_open:
        flash("Ordering is currently closed")
        return redirect('/user/')

    cart = session.get('user_cart', {})
    if not cart:
        flash("Cart is empty")
        return redirect('/user/')

    total = 0
    ordered_items = []

    for item_id, qty in cart.items():
        item = MenuItem.query.get(int(item_id))
        if item:
            total += item.price * qty
            ordered_items.append((item, qty))

    if current_user.wallet_balance < total:
        flash("Insufficient wallet balance")
        return redirect('/user/cart')

    # Deduct wallet
    current_user.wallet_balance -= total

    # ⭐ CREATE ORDER CORRECTLY
    order = Order(
        user_id=current_user.id,
        total_price=total,
        priority=(current_user.role == 'faculty'),
        status='WAITING'
    )

    db.session.add(order)
    db.session.flush()  # get order.id

    for item, qty in ordered_items:
        for _ in range(qty):
            db.session.add(OrderItem(
                order_id=order.id,
                item_name=item.name,
                price=item.price
            ))

    db.session.commit()
    session.pop('user_cart', None)

    flash(f"Order placed successfully! Token No: {order.id}")
    return redirect('/user/')
