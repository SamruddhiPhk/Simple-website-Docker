from flask import Blueprint, render_template

# Create Blueprint
main_bp = Blueprint("main", __name__)


# Home page
@main_bp.route("/")
def home():
    return render_template("index.html")


# Destinations page
@main_bp.route("/destinations")
def destinations():
    return render_template("destinations.html")


# Gallery page
@main_bp.route("/gallery")
def gallery():
    return render_template("gallery.html")


# Packages page
@main_bp.route("/packages")
def packages():
    return render_template("packages.html")


# Contact page
@main_bp.route("/contact")
def contact():
    return render_template("contact.html")


# Register routes
def register_routes(app):
    app.register_blueprint(main_bp)