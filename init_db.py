from app import create_app
from extensions import db
from models.models import User, MenuItem, FacultyProfile
from werkzeug.security import generate_password_hash
from models.models import SystemConfig

app = create_app()

with app.app_context():
    db.create_all()
    if not SystemConfig.query.first():
        config = SystemConfig(ordering_open=True)
        db.session.add(config)
        db.session.commit()

    # -------------------------
    # ADMIN USER
    # -------------------------
    if not User.query.filter_by(username='admin').first():
        admin = User(
            username='admin',
            password=generate_password_hash('admin'),
            name='System Admin',
            university_id='ADMIN-001',
            phone='0000000000',
            email='admin@canteen.local',
            role='admin',
            wallet_balance=0.0
        )
        db.session.add(admin)

    # -------------------------
    # STUDENT USER (TEST)
    # -------------------------
    if not User.query.filter_by(username='student').first():
        student = User(
            username='student',
            password=generate_password_hash('1234'),
            name='Test Student',
            university_id='STU-001',
            phone='01700000000',
            email='student@test.com',
            role='user',
            wallet_balance=500.0
        )
        db.session.add(student)

    # -------------------------
    # FACULTY USER (TEST)
    # -------------------------
    if not User.query.filter_by(username='faculty').first():
        faculty = User(
            username='faculty',
            password=generate_password_hash('1234'),
            name='Test Faculty',
            university_id='FAC-001',
            phone='01800000000',
            email='faculty@test.com',
            role='faculty',
            wallet_balance=0.0
        )
        db.session.add(faculty)
        db.session.flush()  # get faculty.id

        db.session.add(FacultyProfile(
            user_id=faculty.id,
            billing_mode='monthly',
            default_room='Room 301'
        ))

    # -------------------------
    # MENU ITEMS
    # -------------------------
    if MenuItem.query.count() == 0:
        db.session.add(MenuItem(name="Burger", price=120, available=True))
        db.session.add(MenuItem(name="Pizza", price=250, available=True))
        db.session.add(MenuItem(name="Sandwich", price=80, available=True))
        db.session.add(MenuItem(name="Coffee", price=50, available=True))

    db.session.commit()

    print("Database initialized successfully")
    print("Admin   -> admin / admin")
    print("Student -> student / 1234")
    print("Faculty -> faculty / 1234")
