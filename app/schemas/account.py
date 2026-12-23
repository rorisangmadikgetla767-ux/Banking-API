from pydantic import BaseModel, EmailStr, Field
from datetime import datetime, timezone
from uuid import UUID
from decimal import Decimal
from typing import Literal

class AccountCreate(BaseModel):
    account_type: str
    currency: str
    
class AccountResponse(BaseModel):
    id: UUID
    account_number: str
    customer_id: UUID
    account_type: Literal["savings", "current"]
    balance: Decimal
    currency: str
    created_at: datetime
    
class AccountBalanceResponse(BaseModel):
    account_number: str
    balance: Decimal
    currency: str = "ZAR"