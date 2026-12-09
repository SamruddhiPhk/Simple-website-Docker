import os
from flask import Flask

from routes import register_routes
from contact import contact_bp


# Create the main Flask application
app = Flask(__name__)


# Configure secret key for flash messages
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "development-secret-key-change-before-deployment"
)


# Register website page routes
register_routes(app)


# Register contact form routes
app.register_blueprint(contact_bp)


# Start the application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
