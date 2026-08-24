# from typing import Literal
from sqlalchemy import String, Integer,CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
import uuid as uuid_pkg 
from pydantic import Field
from app.database import Base

class Customer(Base):
    __tablename__ = "Customers"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(50),
        unique=True
    )

    category: Mapped[str] = mapped_column(
        String(50)
    )

    address: Mapped[str] = mapped_column(
        String(150)
    )

    opening_balance: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint("opening_balance >=0")
    )