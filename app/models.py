from . import db  # Import db object from __init__.py

# Example User model
# Represents a table in the database
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # Primary key column
    username = db.Column(db.String(80), unique=True, nullable=False)  # Unique username
