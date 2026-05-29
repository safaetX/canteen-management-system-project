from flask import Blueprint, render_template, request, redirect
from flask_login import login_user
from werkzeug.security import check_password_hash
from models.models import User
from flask_login import logout_user, login_required
from extensions import db
from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint('auth', __name__)

@auth.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if not user:
            return render_template(
                'login.html',
                error="User not found"
            )

        if not check_password_hash(user.password, password):
            return render_template(
                'login.html',
                error="Incorrect password"
            )

        login_user(user)

        if user.role == 'admin':
            return redirect('/admin')
        elif user.role == 'user':
            return redirect('/user')
        elif user.role == 'faculty':
            return redirect('/faculty')
        else:
            return render_template(
                'login.html',
                error="Invalid user role"
            )

    return render_template('login.html')

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/')

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        role = request.form['role']   # user / faculty

        username = request.form['username']
        password = request.form['password']

        name = request.form['name']
        university_id = request.form['university_id']
        phone = request.form['phone']
        email = request.form['email']

        room = request.form.get('room')  # only for faculty

        # Prevent duplicate username
        if User.query.filter_by(username=username).first():
            return render_template(
                'register.html',
                error="Username already exists"
            )

        new_user = User(
            username=username,
            password=generate_password_hash(password),
            name=name,
            university_id=university_id,
            phone=phone,
            email=email,
            role=role,
            wallet_balance=0.0 if role == 'faculty' else 00.0
        )

        db.session.add(new_user)
        db.session.commit()

        # Create faculty profile if needed
        if role == 'faculty':
            from models.models import FacultyProfile
            db.session.add(FacultyProfile(
                user_id=new_user.id,
                billing_mode='monthly',
                default_room=room
            ))
            db.session.commit()

        return redirect('/')

    return render_template('register.html')


