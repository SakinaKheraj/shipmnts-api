from sqlalchemy.orm import Session
from app.database import Base

from pydantic import BaseModel, Field

class createItem(BaseModel):
    name: str = Field(min_length=1)
    tax: int