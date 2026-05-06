from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint_is_available():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "KR4 FastAPI project is running"}


def test_custom_exception_a_success_case():
    response = client.get("/exceptions/check-number/10")

    assert response.status_code == 200
    assert response.json()["number"] == 10


def test_custom_exception_a_error_response():
    response = client.get("/exceptions/check-number/-1")

    assert response.status_code == 400
    body = response.json()
    assert body["error_code"] == "CUSTOM_EXCEPTION_A"
    assert body["message"] == "Number must be greater than or equal to zero"


def test_custom_exception_b_error_response():
    response = client.get("/exceptions/resources/999")

    assert response.status_code == 404
    body = response.json()
    assert body["error_code"] == "CUSTOM_EXCEPTION_B"
    assert body["message"] == "Resource with id=999 was not found"


def test_validation_success_response():
    payload = {
        "username": "student",
        "age": 19,
        "email": "student@example.com",
        "password": "password123",
    }

    response = client.post("/validation/users", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert body["message"] == "User payload is valid"
    assert body["user"]["phone"] == "Unknown"


def test_custom_validation_error_response():
    payload = {
        "username": "student",
        "age": 17,
        "email": "bad-email",
        "password": "123",
    }

    response = client.post("/validation/users", json=payload)

    assert response.status_code == 422
    body = response.json()
    assert body["error_code"] == "VALIDATION_ERROR"
    assert body["message"] == "Request validation failed"
    assert isinstance(body["details"], list)
    assert len(body["details"]) >= 3
