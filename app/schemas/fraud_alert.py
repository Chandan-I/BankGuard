from datetime import datetime
from pydantic import BaseModel, ConfigDict

class FraudAlertOut(BaseModel):
    id: int
    transaction_id: int
    reason: str
    status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
