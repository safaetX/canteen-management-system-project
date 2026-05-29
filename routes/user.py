from flask import Blueprint, render_template
from flask_login import login_required, current_user

from models.models import SystemConfig, MenuItem
from utils.queue_logic import (
    get_current_order,
    get_user_active_order,
    calculate_eta_minutes
)

user = Blueprint('user', __name__, url_prefix='/user')


@user.route('/')
@login_required
def dashboard():
    # Ordering open / close status
    config = SystemConfig.query.first()

    # Menu (only available items)
    menu = MenuItem.query.filter_by(available=True).all()

    # Queue tracking defaults
    current_token = None
    my_token = None
    eta = None

    # Current global order
    current_order = get_current_order()
    if current_order:
        current_token = current_order.id

    # User's FIRST active order only
    my_order = get_user_active_order(current_user.id)
    if my_order:
        my_token = my_order.id
        eta = calculate_eta_minutes(my_order)
        if eta is None:
            eta = 0

    return render_template(
        'dashboard_user.html',
        balance=current_user.wallet_balance,
        ordering_open=config.ordering_open if config else True,
        current_token=current_token,
        my_token=my_token,
        eta=eta,
        menu=menu
    )
