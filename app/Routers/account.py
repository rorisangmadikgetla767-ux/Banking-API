from fastapi import APIRouter, Depends
from schemas.account import AccountCreate, AccountResponse, AccountBalanceResponse
from database.connection import SessionLocal
from sqlalchemy.orm import Session, sessionmaker
from models.account import AccountCreate
rutara = APIRouter(
    prefix="/accounts",
    tags=["Accounts"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@rutara.post("/account", response_model=AccountCreate)
def create_account(type = AccountCreate.account_type, db: Session = Depends(get_db)):
    new_account = AccountCreate(
        customer_id = AccountCreate.customer_id,
        account_type = AccountCreate.account_type,
        opening_balance = AccountCreate.balance,
        currency = AccountCreate.currency,
        date = AccountCreate.created_at
    )
    
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    
    
    