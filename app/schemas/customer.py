from pydantic import BaseModel, EmailStr, Field
from datetime import datetime, timezone

class Customer(BaseModel):
    full_name: str = Field(min_length=2)
    email: EmailStr
    password: str = Field(min_length=8)
    create_date: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )