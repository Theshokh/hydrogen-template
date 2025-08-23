import os
from flask import Flask


def create_app(test_config: dict | None = None) -> Flask:
    """Application factory for the Notes app.

    When test_config is provided, it overrides the default configuration.
    """
    app = Flask(__name__, instance_relative_config=True)

    app.config.from_mapping(
        SECRET_KEY="dev",
        DATABASE=os.path.join(app.instance_path, "notes.sqlite"),
    )

    if test_config is not None:
        app.config.update(test_config)
    else:
        # Load the instance config, if it exists, when not testing
        app.config.from_pyfile("config.py", silent=True)

    # Ensure the instance folder exists
    try:
        os.makedirs(app.instance_path, exist_ok=True)
    except OSError:
        pass

    # Register database and blueprints
    from . import db

    db.init_app(app)

    from .routes import bp as notes_bp

    app.register_blueprint(notes_bp)

    @app.route("/healthz")
    def healthcheck():
        return {"status": "ok"}

    return app

