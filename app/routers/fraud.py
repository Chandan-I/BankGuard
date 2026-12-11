from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.fraud_alert import FraudAlert
from app.schemas.fraud_alert import FraudAlertOut

router = APIRouter(prefix="/fraud", tags=["Fraud Alerts"])

@router.get("/alerts", response_model=list[FraudAlertOut])
def list_alerts(db: Session = Depends(get_db)):
    return db.query(FraudAlert).order_by(FraudAlert.created_at.desc()).all()
