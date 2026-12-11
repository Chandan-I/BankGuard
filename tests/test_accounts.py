
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_account():
    customer_response = client.post(
        "/api/customers/",
        json={
            "full_name": "Account Test User",
            "email": "accounttest@example.com",
            "password": "Test@12345"
        }
    )

    customer_id = customer_response.json()["id"]

    response = client.post(
        "/api/accounts/",
        json={
            "customer_id": customer_id,
            "opening_balance": 50000
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["customer_id"] == customer_id
    assert float(data["balance"]) == 50000


def test_get_account():
    customer_response = client.post(
        "/api/customers/",
        json={
            "full_name": "Second Account User",
            "email": "secondaccount@example.com",
            "password": "Test@12345"
        }
    )

    customer_id = customer_response.json()["id"]

    account_response = client.post(
        "/api/accounts/",
        json={
            "customer_id": customer_id,
            "opening_balance": 25000
        }
    )

    account_id = account_response.json()["id"]

    response = client.get(
        f"/api/accounts/{account_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == account_id
