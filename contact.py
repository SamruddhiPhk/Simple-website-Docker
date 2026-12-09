
from flask import Blueprint, request, redirect, url_for, flash
import re

# Create Contact Blueprint
contact_bp = Blueprint("contact", __name__)


# Contact form submission route
@contact_bp.route("/contact", methods=["POST"])
def submit_contact():
    print("CONTACT FORM ROUTE REACHED!", flush=True)
    print("Received form data:", request.form.to_dict(), flush=True)

    # Get form data
    full_name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()

    # Check required fields
    if not full_name or not email or not subject or not message:
        flash("Please fill in all required fields.", "error")
        return redirect(url_for("main.contact"))

    # Validate email format
    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(email_pattern, email):
        flash("Please enter a valid email address.", "error")
        return redirect(url_for("main.contact"))

    # Validate subject option
    allowed_subjects = ["destinations", "packages", "booking", "other"]

    if subject not in allowed_subjects:
        flash("Please select a valid subject.", "error")
        return redirect(url_for("main.contact"))

    # Basic phone validation (optional field)
    if phone and not phone.isdigit():
        flash("Please enter a valid phone number.", "error")
        return redirect(url_for("main.contact"))

    
    # Process the submitted information
    print("\n========== NEW CONTACT FORM SUBMISSION ==========", flush=True)
    print("Name:", full_name, flush=True)
    print("Email:", email, flush=True)
    print("Phone:", phone, flush=True)
    print("Subject:", subject, flush=True)
    print("Message:", message, flush=True)
    print("=================================================\n", flush=True)

    # Display success message
    flash(
        f"Thank you, {full_name}! Your message has been received.",
        "success"
    )

    return redirect(url_for("main.contact"))
