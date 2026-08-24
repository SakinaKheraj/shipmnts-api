from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

class Items(Base):
    __tablename__ = "itemdetails"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True
    )

    unit_price: Mapped[int] = mapped_column(
        Integer,
    )

    qty: Mapped[int] = mapped_column(
        Integer
    )

    