import os
from dotenv import load_dotenv
from flask import Flask
from flask_login import LoginManager
from flask_socketio import SocketIO

from .extensions import db
from .models import User

load_dotenv()

login_manager = LoginManager()
login_manager.login_view = "auth.login"

socketio = SocketIO(cors_allowed_origins="*", async_mode="threading")


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-this-secret")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL",
        "sqlite:///smart_task.db",
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    login_manager.init_app(app)
    socketio.init_app(app)

    from .auth.routes import auth_bp
    from .tasks.routes import tasks_bp
    from .main.routes import main_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(tasks_bp, url_prefix="/tasks")
    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()

    return app
