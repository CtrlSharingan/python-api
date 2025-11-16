from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

# Initialize the database object
db = SQLAlchemy()

def create_app():
    """
    Flask application factory function.
    - Loads environment variables from .env
    - Configures Flask app
    - Registers routes
    - Initializes the database
    """
    load_dotenv()  # Load environment variables from .env file
    app = Flask(__name__)
    
    # Configure database URI
    # Uses DATABASE_URL from .env or defaults to sqlite
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///db.sqlite3')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Disable unnecessary warnings
    
    db.init_app(app)  # Connect SQLAlchemy with Flask app

    # Import and register routes from routes.py
    from .routes import api
    app.register_blueprint(api)

    return app
