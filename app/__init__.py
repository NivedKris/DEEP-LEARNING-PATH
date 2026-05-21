from flask import Flask
from flask_login import LoginManager
from config import Config
from app.oauth import init_oauth
from app.db import get_db, progress

login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    login_manager.init_app(app)
    login_manager.login_view = 'main.login'
    init_oauth(app)

    # Ensure unique index on progress collection
    with app.app_context():
        try:
            progress().create_index([("user_id", 1), ("topic_id", 1)], unique=True)
        except Exception:
            pass  # index may already exist

    from app.routes import main
    app.register_blueprint(main)

    from app.seed import seed_command
    app.cli.add_command(seed_command)

    return app

from app.user import User
from app.db import users
from bson import ObjectId

@login_manager.user_loader
def load_user(user_id):
    doc = users().find_one({'_id': ObjectId(user_id)})
    return User(doc) if doc else None
