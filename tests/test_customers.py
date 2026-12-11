from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_customer():
    response = client.post(
        "/api/customers/",
        json={
            "full_name": "Test User",
            "email": "testuser@example.com",
            "password": "Test@12345"
        }
    )

    assert response.status_code == 201
    data = response.json()

    assert data["full_name"] == "Test User"
    assert data["email"] == "testuser@example.com"


def test_get_customer():
    response = client.post(
        "/api/customers/",
        json={
            "full_name": "Another User",
            "email": "another@example.com",
            "password": "Test@12345"
        }
    )

    customer_id = response.json()["id"]

    get_response = client.get(
        f"/api/customers/{customer_id}"
    )

    assert get_response.status_code == 200
    assert get_response.json()["id"] == customer_id
