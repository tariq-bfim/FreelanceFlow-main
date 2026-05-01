from flask import Blueprint

# Define the blueprint
client_bp = Blueprint('client', __name__)

@client_bp.route('/')
def list_clients():
    """Placeholder route to list all clients."""
    return "Client list coming soon."

@client_bp.route('/test')
def test():
    """Simple test route for testing the blueprint."""
    return "Client blueprint is working."
