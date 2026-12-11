from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.account import Account
from app.schemas.account import AccountCreate, AccountOut
from app.services.account_service import create_account

router = APIRouter(prefix="/accounts", tags=["Accounts"])

@router.post("/", response_model=AccountOut, status_code=201)
def add_account(payload: AccountCreate, db: Session = Depends(get_db)):
    return create_account(db, payload.customer_id, payload.opening_balance)

@router.get("/{account_id}", response_model=AccountOut)
def get_account(account_id: int, db: Session = Depends(get_db)):
    account = db.get(Account, account_id)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account
