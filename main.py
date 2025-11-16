from app import create_app, db

# Create the Flask app using the factory function
app = create_app()

if __name__ == "__main__":
    # Create database tables (if they don't exist yet)
    with app.app_context():
        db.create_all()
    
    # Run the Flask development server
    # Accessible at http://127.0.0.1:5000/
    app.run(debug=True)
