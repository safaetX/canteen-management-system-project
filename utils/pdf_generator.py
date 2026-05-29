from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_invoice_pdf(file_path, faculty_name, month, amount):
    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Canteen Monthly Invoice")

    c.setFont("Helvetica", 12)
    c.drawString(50, height - 100, f"Faculty: {faculty_name}")
    c.drawString(50, height - 130, f"Billing Month: {month}")
    c.drawString(50, height - 160, f"Total Amount: ৳{amount}")

    c.drawString(50, height - 220, "Status: Unpaid")
    c.drawString(50, height - 260, f"Generated on: {datetime.now().strftime('%Y-%m-%d')}")

    c.showPage()
    c.save()
