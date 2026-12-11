
import jwt

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.customer import Customer
from app.core.security import decode_access_token


bearer_scheme = HTTPBearer(auto_error=False)


def get_current_customer(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db)
):
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired authentication token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if credentials is None:
        raise unauthorized

    try:
        payload = decode_access_token(credentials.credentials)
        customer_id = int(payload.get("sub"))

        if customer_id <= 0:
            raise unauthorized

    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise unauthorized

    customer = db.get(Customer, customer_id)

    if customer is None:
        raise unauthorized

    return customer
