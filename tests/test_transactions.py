
from fastapi.testclient import TestClient
from app.main import app
import uuid
client = TestClient(app)

def create_account(email, balance=50000):

    unique_email = (
        f"{email.split('@')[0]}-{uuid.uuid4().hex}@example.com"
    )

    customer_response = client.post(
        "/api/customers/",
        json={
            "full_name": "Transaction Test User",
            "email": unique_email,
            "password": "Test@12345"
        }
    )

    assert customer_response.status_code == 201, customer_response.json()

    customer_id = customer_response.json()["id"]

    account_response = client.post(
        "/api/accounts/",
        json={
            "customer_id": customer_id,
            "opening_balance": balance
        }
    )

    assert account_response.status_code == 201, account_response.json()

    return account_response.json()["id"]


def test_deposit():
    account_id = create_account("deposit@example.com")

    response = client.post(
        f"/api/transactions/deposit/{account_id}",
        json={"amount": 10000}
    )

    assert response.status_code == 200

    account_response = client.get(
        f"/api/accounts/{account_id}"
    )

    assert account_response.status_code == 200
    assert float(account_response.json()["balance"]) == 60000


def test_withdraw():
    account_id = create_account("withdraw@example.com")

    response = client.post(
        f"/api/transactions/withdraw/{account_id}",
        json={"amount": 5000}
    )

    assert response.status_code == 200

    account_response = client.get(
        f"/api/accounts/{account_id}"
    )

    assert account_response.status_code == 200
    assert float(account_response.json()["balance"]) == 45000


def test_insufficient_balance():
    account_id = create_account("insufficient@example.com")

    response = client.post(
        f"/api/transactions/withdraw/{account_id}",
        json={"amount": 100000}
    )

    assert response.status_code == 400


def test_transfer():
    source_id = create_account("source@example.com", 50000)
    destination_id = create_account("destination@example.com", 10000)

    response = client.post(
        "/api/transactions/transfer",
        json={
            "source_account_id": source_id,
            "destination_account_id": destination_id,
            "amount": 5000
        }
    )

    assert response.status_code == 200
