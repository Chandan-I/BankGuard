# BankGuard — Banking Transaction & Fraud Detection System

A learning-focused banking backend MVP built with Python, FastAPI, SQLAlchemy and PostgreSQL.

## Features
- Customer registration and lookup
- Bank account creation and lookup
- Deposits, withdrawals and transfers
- Transaction history
- Basic rule-based fraud alerts

## Setup
1. Create a PostgreSQL database named `bankguard`.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and update the database password.
5. Start the API: `uvicorn app.main:app --reload`
6. Open `http://127.0.0.1:8000/docs`

Tables are created automatically for this learning MVP. For a production system, use Alembic migrations, authentication, stronger controls and security review.

## Suggested development order
1. Database connection and models
2. Customer endpoints
3. Account endpoints
4. Deposit and withdrawal
5. Atomic transfers
6. Fraud rules and alerts
7. Automated tests
