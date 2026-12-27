from pydantic import BaseModel, Field, StringConstraints
from typing import Annotated, Literal
from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint, Numeric, Date
from decimal import Decimal
from sqlalchemy.orm import declarative_base
from uuid import UUID

base = declarative_base()

class AccountCreate(base):
    __tablename__= "accountsCreate"
    id = Column(UUID,primary_key=True)
    customer_id = Column(UUID, ForeignKey())
    account_type = Column(String)
    balance = Column(Numeric(12,2), default=0)
    currency = Column(Literal["ZAR"])
    created_at = Column(Date, nullable=False)