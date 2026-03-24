from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_login_success_and_verify() -> None:
    login_response = client.post(
        "/auth/login", json={"username": "naghm", "password": "password123"}
    )
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]

    verify_response = client.post("/auth/verify", json={"token": token})
    assert verify_response.status_code == 200
    assert verify_response.json()["status"] == "valid"
    assert verify_response.json()["subject"] == "naghm"


def test_login_invalid_password() -> None:
    response = client.post("/auth/login", json={"username": "naghm", "password": "bad"})
    assert response.status_code == 401
