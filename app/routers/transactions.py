from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.transaction import Transaction
from app.schemas.transaction import MoneyRequest, TransferRequest
from app.services.transaction_service import deposit, withdraw, transfer

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.post("/deposit/{account_id}")
def make_deposit(account_id: int, payload: MoneyRequest, db: Session = Depends(get_db)):
    return deposit(db, account_id, payload.amount)

@router.post("/withdraw/{account_id}")
def make_withdrawal(account_id: int, payload: MoneyRequest, db: Session = Depends(get_db)):
    return withdraw(db, account_id, payload.amount)

@router.post("/transfer")
def make_transfer(payload: TransferRequest, db: Session = Depends(get_db)):
    return transfer(db, payload.source_account_id, payload.destination_account_id, payload.amount)

@router.get("/account/{account_id}")
def transaction_history(account_id: int, db: Session = Depends(get_db)):
    return db.query(Transaction).filter(Transaction.account_id == account_id).order_by(Transaction.created_at.desc()).all()
