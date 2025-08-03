from flask import Flask
from .db import init_db
from .routes import register_routes

def create_app():
    app = Flask(__name__)

    # Initialize database
    init_db()

    # Register all routes
    register_routes(app)

    return app
