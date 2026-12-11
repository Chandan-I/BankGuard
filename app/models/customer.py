
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    full_name: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(
        String(255), unique=True, index=True, nullable=False
    )

    # Stores the hashed password, never the original password
    password_hash: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    accounts: Mapped[list["Account"]] = relationship(
        back_populates="customer"
    )
