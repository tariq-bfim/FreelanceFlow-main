from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

db = SQLAlchemy()


def ensure_alerts_is_read_column():
    columns = db.session.execute(text("PRAGMA table_info(alerts)")).fetchall()
    column_names = {row._mapping["name"] for row in columns}
    if 'is_read' not in column_names:
        try:
            db.session.execute(text("ALTER TABLE alerts ADD COLUMN is_read BOOLEAN NOT NULL DEFAULT 0"))
            db.session.commit()
        except OperationalError as exc:
            # Guard against race/reload scenarios where the column is added between check and ALTER.
            if "duplicate column name" in str(exc).lower():
                db.session.rollback()
            else:
                raise

def create_app(config_class='config.Config'):
    """
    Application factory function.
    Initializes the Flask app, extensions, and registers blueprints.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    
    # Register Blueprints
    from app.routes.auth import auth_bp
    from app.routes.client import client_bp
    from app.routes.project import project_bp
    from app.routes.payment import payment_bp
    from app.routes.ai import ai_bp
    from app.routes.alert import alert_bp, generate_alerts

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(client_bp, url_prefix='/clients')
    app.register_blueprint(project_bp, url_prefix='/projects')
    app.register_blueprint(payment_bp, url_prefix='/payments')
    app.register_blueprint(ai_bp, url_prefix='/ai')
    app.register_blueprint(alert_bp, url_prefix='/alerts')
    app.add_url_rule('/generate-alert', endpoint='generate_alert_direct', view_func=generate_alerts)

    with app.app_context():
        db.create_all()
        ensure_alerts_is_read_column()

    # A simple dashboard route
    @app.route('/')
    def index():
        from flask import render_template
        return render_template('dashboard.html')

    return app
