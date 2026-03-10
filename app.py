"""
Main Application Entry Point: Smart Campus Management System
This file initializes the Flask app, database, and registers all blueprints (modules).
"""

from flask import Flask, redirect, url_for
from flask_login import LoginManager
from flask_migrate import Migrate
from config import Config
from models import db, User
import os

# 1. Initialize the Flask application
app = Flask(__name__)
app.config.from_object(Config)

# 2. Setup the database connection (SQLite by default)
db.init_app(app)
migrate = Migrate(app, db)

# 3. Setup Login Management (Handles user sessions)
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    """Callback to reload a user from the session ID."""
    return User.query.get(int(user_id))

# 4. Import and Register Blueprints (Modules)
# These keep our code organized by role/function
from routes.auth import auth as auth_blueprint
from routes.admin import admin as admin_blueprint
from routes.faculty import faculty as faculty_blueprint
from routes.student import student as student_blueprint

app.register_blueprint(auth_blueprint, url_prefix='/auth')
app.register_blueprint(admin_blueprint, url_prefix='/admin')
app.register_blueprint(faculty_blueprint, url_prefix='/faculty')
app.register_blueprint(student_blueprint, url_prefix='/student')

# 5. Default Route (Redirect to Login)
@app.route('/')
def index():
    return redirect(url_for('auth.login'))

# 6. Run the application
if __name__ == '__main__':
    with app.app_context():
        # Automatically create database tables if they don't exist
        db.create_all() 
    app.run(debug=True)
