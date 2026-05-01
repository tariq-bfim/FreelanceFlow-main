from flask import Blueprint, render_template

# Define the blueprint
auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login')
def login():
    """Placeholder route for user login."""
    return render_template('login.html')

@auth_bp.route('/register')
def register():
    """Placeholder route for user registration."""
    return render_template('register.html')
