from flask import Blueprint

# Define the blueprint
ai_bp = Blueprint('ai', __name__)

@ai_bp.route('/insights')
def insights():
    """Placeholder route for AI-based suggestions."""
    return "Smart AI insights coming soon."

@ai_bp.route('/test')
def test():
    """Simple test route for testing the blueprint."""
    return "AI blueprint is working."
