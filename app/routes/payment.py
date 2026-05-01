from flask import Blueprint

# Define the blueprint
payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/')
def list_payments():
    """Placeholder route to list all payments."""
    return "Payment tracking coming soon."

@payment_bp.route('/test')
def test():
    """Simple test route for testing the blueprint."""
    return "Payment blueprint is working."
