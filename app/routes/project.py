from flask import Blueprint

# Define the blueprint
project_bp = Blueprint('project', __name__)

@project_bp.route('/')
def list_projects():
    """Placeholder route to list all projects."""
    return "Project list coming soon."

@project_bp.route('/test')
def test():
    """Simple test route for testing the blueprint."""
    return "Project blueprint is working."
