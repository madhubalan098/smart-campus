"""
Authentication Module: Smart Campus management
Handles User Session Management (Login/Logout) and Role-based Redirection.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from models import User, db
from werkzeug.security import check_password_hash

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    """Form processing for university portal login."""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        remember = True if request.form.get('remember') else False

        # Attempt to find the user by unique email
        user = User.query.filter_by(email=email).first()

        # Simple verification check
        if not user or not user.check_password(password):
            flash('Login Failed: Please check your email and password.')
            return redirect(url_for('auth.login'))

        # Starts the session
        login_user(user, remember=remember)

        # Automated role-based redirection
        if user.role == 'admin':
            return redirect(url_for('admin.dashboard'))
        elif user.role == 'faculty':
            return redirect(url_for('faculty.dashboard'))
        elif user.role == 'student':
            return redirect(url_for('student.dashboard'))
            
    return render_template('login.html')

@auth.route('/logout')
@login_required
def logout():
    """Ends the user session and redirects to the login screen."""
    logout_user()
    flash('You have been logged out of the portal.')
    return redirect(url_for('auth.login'))
