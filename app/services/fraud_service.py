from decimal import Decimal
from sqlalchemy.orm import Session
from app.models.fraud_alert import FraudAlert

HIGH_VALUE_LIMIT = Decimal("100000.00")

def inspect_transaction(db: Session, transaction):
    reasons = []
    if transaction.amount >= HIGH_VALUE_LIMIT:
        reasons.append("Transaction amount meets or exceeds the high-value threshold.")

    if reasons:
        for reason in reasons:
            db.add(FraudAlert(transaction_id=transaction.id, reason=reason))
    return reasons
