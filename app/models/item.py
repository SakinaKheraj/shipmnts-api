from sqlalchemy import String, Integer, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import items
from pydantic import Field
from app.database import Base

class Item(Base):
    __tablename__ = "Items"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(50)
    )

    tax: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint(" tax >= 0 AND tax <= 28", name="check_tax_range")
    )

