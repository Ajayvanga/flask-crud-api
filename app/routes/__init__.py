from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import config

db = SQLAlchemy()


def create_app(config_name="default"):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)

    # Register blueprints
    from app.routes.tasks import tasks_bp
    app.register_blueprint(tasks_bp, url_prefix="/api/v1/tasks")

    # Register error handlers
    from app.utils.error_handlers import register_error_handlers
    register_error_handlers(app)

    # Create tables on first run
    with app.app_context():
        db.create_all()

    return app