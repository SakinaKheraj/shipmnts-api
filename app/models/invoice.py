from sqlalchemy import JSON, String, Integer, ForeignKey, DATE
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date
from typing import List

from app.database import Base

class Invoice(Base):
    __tablename__ = "Invoices"

    id: Mapped[str] = mapped_column(
        String(50),
        primary_key=True,
        index=True,
    )

    customer_id: Mapped[int] = mapped_column(
        ForeignKey("Customers.id"),
        index=True
    )

    date: Mapped[date] = mapped_column(
        DATE,
    )

    items: Mapped[List[str]] = mapped_column(
        JSON,
        default=list
    )