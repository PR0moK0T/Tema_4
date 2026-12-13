from flask import Flask

from .routes import bp


def create_app():
    app = Flask(__name__)
    app.json.ensure_ascii = False
    app.register_blueprint(bp)
    return app