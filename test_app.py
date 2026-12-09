
import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test-secret-key"

    with app.test_client() as client:
        yield client


# ---------------------------------------
# WEBSITE ROUTE TESTS
# ---------------------------------------

def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


def test_destinations(client):
    response = client.get("/destinations")
    assert response.status_code == 200


def test_gallery(client):
    response = client.get("/gallery")
    assert response.status_code == 200


def test_packages(client):
    response = client.get("/packages")
    assert response.status_code == 200


def test_contact_page(client):
    response = client.get("/contact")
    assert response.status_code == 200


# ---------------------------------------
# INVALID URL TEST
# ---------------------------------------

def test_invalid_url(client):
    response = client.get("/invalid-page")
    assert response.status_code == 404


# ---------------------------------------
# CONTACT FORM TEST DATA
# ---------------------------------------

valid_form_data = {
    "full_name": "Test User",
    "email": "test@example.com",
    "phone": "9876543210",
    "subject": "destinations",
    "message": "I want to know about destinations."
}


def get_flashes(client):
    with client.session_transaction() as session:
        return session.get("_flashes", [])


# ---------------------------------------
# CONTACT FORM VALIDATION TESTS
# ---------------------------------------

def test_empty_contact_form(client):
    response = client.post(
        "/contact",
        data={},
        follow_redirects=False
    )

    assert response.status_code == 302
    assert response.location.endswith("/contact")

    flashes = get_flashes(client)
    assert any(
        "Please fill in all required fields." in message
        for category, message in flashes
    )


def test_invalid_email(client):
    data = valid_form_data.copy()
    data["email"] = "invalid-email"

    response = client.post("/contact", data=data)

    assert response.status_code == 302

    flashes = get_flashes(client)
    assert any(
        "Please enter a valid email address." in message
        for category, message in flashes
    )


def test_invalid_subject(client):
    data = valid_form_data.copy()
    data["subject"] = "invalid-subject"

    response = client.post("/contact", data=data)

    assert response.status_code == 302

    flashes = get_flashes(client)
    assert any(
        "Please select a valid subject." in message
        for category, message in flashes
    )


def test_invalid_phone(client):
    data = valid_form_data.copy()
    data["phone"] = "abc123"

    response = client.post("/contact", data=data)

    assert response.status_code == 302

    flashes = get_flashes(client)
    assert any(
        "Please enter a valid phone number." in message
        for category, message in flashes
    )


def test_valid_contact_form(client):
    response = client.post(
        "/contact",
        data=valid_form_data
    )

    assert response.status_code == 302
    assert response.location.endswith("/contact")

    flashes = get_flashes(client)
    assert any(
        "Thank you, Test User!" in message
        for category, message in flashes
    )


def test_contact_form_without_optional_phone(client):
    data = valid_form_data.copy()
    data["phone"] = ""

    response = client.post("/contact", data=data)

    assert response.status_code == 302

    flashes = get_flashes(client)
    assert any(
        "Thank you, Test User!" in message
        for category, message in flashes
    )
