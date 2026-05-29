from flask import Flask
from flask_login import LoginManager
from extensions import db
from models.models import User
import os


def create_app():
    app = Flask(__name__)

    # -------------------------
    # CONFIG
    # -------------------------
    app.config['SECRET_KEY'] = 'secret-key'

    # ✅ ABSOLUTE DB PATH (CRITICAL FIX)
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'canteen.db')

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # -------------------------
    # INIT EXTENSIONS
    # -------------------------
    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # -------------------------
    # CREATE DATABASE & TABLES
    # -------------------------
    with app.app_context():
        db.create_all()

    # -------------------------
    # REGISTER BLUEPRINTS
    # -------------------------
    from routes.auth import auth
    from routes.user import user
    from routes.user_cart import user_cart
    from routes.faculty import faculty
    from routes.admin import admin
    from routes.faculty_cart import faculty_cart

    app.register_blueprint(auth)
    app.register_blueprint(user)
    app.register_blueprint(user_cart)
    app.register_blueprint(faculty_cart)
    app.register_blueprint(faculty)
    app.register_blueprint(admin)
    

    return app


# -------------------------
# RUN APP
# -------------------------
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
