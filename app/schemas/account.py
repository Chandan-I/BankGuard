from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

class AccountCreate(BaseModel):
    customer_id: int
    opening_balance: Decimal = Field(default=Decimal("0.00"), ge=0, max_digits=14, decimal_places=2)

class AccountOut(BaseModel):
    id: int
    account_number: str
    balance: Decimal
    status: str
    customer_id: int
    model_config = ConfigDict(from_attributes=True)
