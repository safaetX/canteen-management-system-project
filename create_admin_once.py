from app import create_app
from extensions import db
from models.models import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    existing = User.query.filter_by(username='admin').first()

    if existing:
        print("Admin already exists")
    else:
        admin = User(
            username='admin',
            password=generate_password_hash('admin'),
            name='Admin',
            university_id='ADMIN',
            phone='0000000000',
            email='admin@cms.com',
            role='admin',
            wallet_balance=0.0
        )
        db.session.add(admin)
        db.session.commit()
        print("Admin created successfully")
