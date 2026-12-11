from decimal import Decimal
from pydantic import BaseModel, Field

class MoneyRequest(BaseModel):
    amount: Decimal = Field(gt=0, max_digits=14, decimal_places=2)

class TransferRequest(MoneyRequest):
    source_account_id: int
    destination_account_id: int

class TransactionOut(BaseModel):
    id: int
    account_id: int
    transaction_type: str
    amount: Decimal
    related_account_id: int | None
    created_at: str
