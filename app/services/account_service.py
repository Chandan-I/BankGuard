from decimal import Decimal
from uuid import uuid4
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.account import Account
from app.models.customer import Customer

def create_account(db: Session, customer_id: int, opening_balance: Decimal):
    customer = db.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    account = Account(
        account_number=uuid4().hex[:12].upper(),
        customer_id=customer_id,
        balance=opening_balance,
    )
    db.add(account)
    db.commit()
    db.refresh(account)
    return account
