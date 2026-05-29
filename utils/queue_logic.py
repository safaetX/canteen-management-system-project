from models.models import Order

ORDER_TIME_MINUTES = 5


# -----------------------
# QUEUE HELPERS
# -----------------------

def get_faculty_queue():
    """
    Faculty orders waiting in queue (priority)
    """
    return Order.query.filter_by(
        priority=True,
        status='WAITING'
    ).order_by(Order.id.asc()).all()


def get_student_queue():
    """
    Student orders waiting in queue
    """
    return Order.query.filter_by(
        priority=False,
        status='WAITING'
    ).order_by(Order.id.asc()).all()


def get_current_order():
    """
    The order currently being served.
    Set manually by admin.
    """
    return Order.query.filter_by(status='SERVING').first()


def get_user_active_order(user_id):
    """
    Return ONLY the user's first active order,
    ordered exactly like the global queue.
    """
    faculty = Order.query.filter_by(
        user_id=user_id,
        priority=True
    ).filter(Order.status.in_(['WAITING', 'SERVING'])) \
     .order_by(Order.id.asc()).first()

    if faculty:
        return faculty

    return Order.query.filter_by(
        user_id=user_id,
        priority=False
    ).filter(Order.status.in_(['WAITING', 'SERVING'])) \
     .order_by(Order.id.asc()).first()


# -----------------------
# ETA LOGIC (POSITION BASED)
# -----------------------

def calculate_eta_minutes(order):
    """
    ETA = number of orders ahead × 5 minutes
    Works even if serving has not started.
    """
    if not order:
        return None

    faculty = get_faculty_queue()
    students = get_student_queue()

    # If this order is currently being served
    if order.status == 'SERVING':
        return 0

    # Faculty order ETA
    if order.priority:
        if order not in faculty:
            return None
        orders_ahead = faculty.index(order)

    # Student order ETA
    else:
        if order not in students:
            return None
        orders_ahead = len(faculty) + students.index(order)

    return orders_ahead * ORDER_TIME_MINUTES


# -----------------------
# NO AUTO-CANCEL
# -----------------------

def auto_cancel_missed_student_orders():
    """
    Disabled by design.
    Admin controls serving manually.
    """
    return
