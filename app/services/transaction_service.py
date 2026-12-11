from decimal import Decimal
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.account import Account
from app.models.transaction import Transaction
from app.services.fraud_service import inspect_transaction

def _get_account(db: Session, account_id: int, lock: bool = False):
    stmt = select(Account).where(Account.id == account_id)
    if lock:
        stmt = stmt.with_for_update()
    account = db.scalar(stmt)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    if account.status != "active":
        raise HTTPException(status_code=400, detail="Account is not active")
    return account

def _record(db: Session, account_id: int, kind: str, amount: Decimal, related_id=None):
    tx = Transaction(account_id=account_id, transaction_type=kind, amount=amount, related_account_id=related_id)
    db.add(tx)
    db.flush()
    inspect_transaction(db, tx)
    return tx

def deposit(db: Session, account_id: int, amount: Decimal):
    try:
        account = _get_account(db, account_id, lock=True)
        account.balance += amount
        tx = _record(db, account.id, "deposit", amount)
        db.commit()
        db.refresh(tx)
        return tx
    except Exception:
        db.rollback()
        raise

def withdraw(db: Session, account_id: int, amount: Decimal):
    try:
        account = _get_account(db, account_id, lock=True)
        if account.balance < amount:
            raise HTTPException(status_code=400, detail="Insufficient funds")
        account.balance -= amount
        tx = _record(db, account.id, "withdrawal", amount)
        db.commit()
        db.refresh(tx)
        return tx
    except Exception:
        db.rollback()
        raise

def transfer(db: Session, source_id: int, destination_id: int, amount: Decimal):
    if source_id == destination_id:
        raise HTTPException(status_code=400, detail="Source and destination must differ")
    try:
        # Lock rows in sorted order to reduce deadlock risk on concurrent transfers.
        accounts = {}
        for account_id in sorted([source_id, destination_id]):
            accounts[account_id] = _get_account(db, account_id, lock=True)
        source, destination = accounts[source_id], accounts[destination_id]
        if source.balance < amount:
            raise HTTPException(status_code=400, detail="Insufficient funds")
        source.balance -= amount
        destination.balance += amount
        debit = _record(db, source_id, "transfer_out", amount, destination_id)
        _record(db, destination_id, "transfer_in", amount, source_id)
        db.commit()
        db.refresh(debit)
        return debit
    except Exception:
        db.rollback()
        raise
