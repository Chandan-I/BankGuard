
from fastapi import FastAPI, Depends

from app.database.base import Base
from app.database.connection import engine
from app import models

from app.core.dependencies import get_current_customer
from app.routers import customers, accounts, transactions, fraud, auth


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="BankGuard API",
    description="Banking transaction management and rule-based fraud alerts",
    version="1.0.0",
)

# Public authentication and registration
app.include_router(customers.router, prefix="/api")
app.include_router(auth.router, prefix="/api")

# Protected banking endpoints
app.include_router(
    accounts.router,
    prefix="/api",
    dependencies=[Depends(get_current_customer)]
)

app.include_router(
    transactions.router,
    prefix="/api",
    dependencies=[Depends(get_current_customer)]
)

app.include_router(
    fraud.router,
    prefix="/api",
    dependencies=[Depends(get_current_customer)]
)


@app.get("/")
def root():
    return {"message": "BankGuard API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}
