from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from extensions import db
from models.models import MenuItem, User, Order, Invoice, SystemConfig
from sqlalchemy import func
from datetime import datetime

admin = Blueprint('admin', __name__, url_prefix='/admin')


# -----------------------
# ADMIN DASHBOARD
# -----------------------
@admin.route('/')
@login_required
def dashboard():
    menu = MenuItem.query.all()
    users = User.query.filter(User.role != 'admin').all()
    orders = Order.query.order_by(Order.id.asc()).all()

    config = SystemConfig.query.first()
    if not config:
        config = SystemConfig(ordering_open=True)
        db.session.add(config)
        db.session.commit()

    current_order = Order.query.filter_by(status='SERVING').first()

    return render_template(
        'dashboard_admin.html',
        menu=menu,
        users=users,
        orders=orders,
        ordering_open=config.ordering_open,
        current_order=current_order
    )


# -----------------------
# NEXT ORDER (MANUAL)
# -----------------------
@admin.route('/next-order')
@login_required
def next_order():
    # Finish current order
    current = Order.query.filter_by(status='SERVING').first()
    if current:
        current.status = 'DONE'

    # Faculty priority first
    next_order = Order.query.filter_by(
        priority=True,
        status='WAITING'
    ).order_by(Order.id.asc()).first()

    # Then students
    if not next_order:
        next_order = Order.query.filter_by(
            priority=False,
            status='WAITING'
        ).order_by(Order.id.asc()).first()

    if next_order:
        next_order.status = 'SERVING'

    db.session.commit()
    return redirect(url_for('admin.dashboard'))


# -----------------------
# MENU MANAGEMENT
# -----------------------
@admin.route('/menu/add', methods=['POST'])
@login_required
def add_menu():
    name = request.form['name']
    price = float(request.form['price'])

    db.session.add(MenuItem(name=name, price=price, available=True))
    db.session.commit()
    flash("Menu item added")
    return redirect(url_for('admin.dashboard'))


@admin.route('/menu/toggle/<int:item_id>')
@login_required
def toggle_menu(item_id):
    item = MenuItem.query.get(item_id)
    item.available = not item.available
    db.session.commit()
    return redirect(url_for('admin.dashboard'))


@admin.route('/menu/delete/<int:item_id>')
@login_required
def delete_menu(item_id):
    item = MenuItem.query.get(item_id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for('admin.dashboard'))


# -----------------------
# WALLET RECHARGE
# -----------------------
@admin.route('/wallet/recharge', methods=['POST'])
@login_required
def recharge_wallet():
    user_id = int(request.form['user_id'])
    amount = float(request.form['amount'])

    user = User.query.get(user_id)
    user.wallet_balance += amount
    db.session.commit()

    flash("Wallet recharged successfully")
    return redirect(url_for('admin.dashboard'))


# -----------------------
# ORDER STATUS UPDATE (OPTIONAL MANUAL OVERRIDE)
# -----------------------
@admin.route('/order/status', methods=['POST'])
@login_required
def update_order_status():
    order_id = int(request.form['order_id'])
    status = request.form['status']

    order = Order.query.get(order_id)
    order.status = status
    db.session.commit()

    return redirect(url_for('admin.dashboard'))


# -----------------------
# REPORTS
# -----------------------
@admin.route('/reports')
@login_required
def reports():
    daily_total = db.session.query(func.sum(Order.total_price)).scalar() or 0
    monthly_total = db.session.query(func.sum(Invoice.total_amount)).scalar() or 0

    return render_template(
        'admin_reports.html',
        daily_total=daily_total,
        monthly_total=monthly_total
    )


# -----------------------
# TOGGLE ORDERING
# -----------------------
@admin.route('/toggle-orders')
@login_required
def toggle_orders():
    config = SystemConfig.query.first()
    config.ordering_open = not config.ordering_open
    db.session.commit()
    return redirect('/admin/')
