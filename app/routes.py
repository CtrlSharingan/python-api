from flask import Blueprint, jsonify

# Create a Blueprint for API routes
# Blueprints allow modular route organization
api = Blueprint('api', __name__)

@api.route('/')
def home():
    """
    Root route of the API
    Returns a simple JSON response
    """
    return jsonify({"message": "Hello, Backend!"})
