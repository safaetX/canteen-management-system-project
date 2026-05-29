from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.models import Invoice

from models.models import SystemConfig, FacultyProfile, MenuItem
from utils.queue_logic import (
    get_current_order,
    get_user_active_order,
    calculate_eta_minutes
)
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from flask import send_file
import io
from flask import render_template
from models.models import Invoice

faculty = Blueprint('faculty', __name__, url_prefix='/faculty')


@faculty.route('/')
@login_required
def dashboard():
    # Ordering open / close status
    config = SystemConfig.query.first()

    # Faculty profile (optional)
    profile = FacultyProfile.query.filter_by(
        user_id=current_user.id
    ).first()

    # Menu (available items only)
    menu = MenuItem.query.filter_by(available=True).all()

    # Queue tracking
    current_token = None
    my_token = None
    eta = None

    # Current global order
    current_order = get_current_order()
    if current_order:
        current_token = current_order.id

    # Faculty's FIRST active order only
    my_order = get_user_active_order(current_user.id)
    if my_order:
        my_token = my_order.id
        eta = calculate_eta_minutes(my_order)
        if eta is None:
            eta = 0

    return render_template(
        'dashboard_faculty.html',
        balance=current_user.wallet_balance,
        ordering_open=config.ordering_open if config else True,
        current_token=current_token,
        my_token=my_token,
        eta=eta,
        profile=profile,
        menu=menu
    )



@faculty.route('/billing')
@login_required
def billing():
    invoices = Invoice.query.filter_by(
        faculty_user_id=current_user.id
    ).order_by(Invoice.month.desc()).all()

    return render_template(
        'faculty_billing.html',
        invoices=invoices
    )


@faculty.route('/billing/pdf/<int:invoice_id>')
@login_required
def billing_pdf(invoice_id):
    invoice = Invoice.query.get_or_404(invoice_id)

    # Security check: faculty can only access own invoice
    if invoice.faculty_user_id != current_user.id:
        flash("Unauthorized access")
        return redirect('/faculty/billing')

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)

    c.setFont("Helvetica", 12)
    c.drawString(100, 800, "Canteen Management System")
    c.drawString(100, 770, f"Faculty Invoice")
    c.drawString(100, 740, f"Month: {invoice.month}")
    c.drawString(100, 710, f"Total Amount: ৳{invoice.total_amount}")
    c.drawString(100, 680, f"Status: {'Paid' if invoice.paid else 'Unpaid'}")

    c.showPage()
    c.save()

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"invoice_{invoice.month}.pdf",
        mimetype='application/pdf'
    )
