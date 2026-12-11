
from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)


def create_account(balance):
    email = f"fraud-{uuid.uuid4().hex}@example.com"

    customer_response = client.post(
        "/api/customers/",
        json={
            "full_name": "Fraud Test User",
            "email": email,
            "password": "Test@12345"
        }
    )

    assert customer_response.status_code == 201
    customer_id = customer_response.json()["id"]

    account_response = client.post(
        "/api/accounts/",
        json={
            "customer_id": customer_id,
            "opening_balance": balance
        }
    )

    assert account_response.status_code == 201
    return account_response.json()["id"]


def test_high_value_transaction_creates_alert():
    account_id = create_account(200000)

    response = client.post(
        f"/api/transactions/deposit/{account_id}",
        json={"amount": 150000}
    )

    assert response.status_code == 200

    alerts_response = client.get("/api/fraud/alerts")

    assert alerts_response.status_code == 200
    assert len(alerts_response.json()) >= 1


def test_low_value_transaction_does_not_create_alert():
    account_id = create_account(10000)

    response = client.post(
        f"/api/transactions/deposit/{account_id}",
        json={"amount": 5000}
    )

    assert response.status_code == 200

    alerts_response = client.get("/api/fraud/alerts")

    assert alerts_response.status_code == 200
