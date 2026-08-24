from sqlalchemy.orm import Session
from app.database import Base
from fastapi import status
from typing import Literal
import uuid
from pydantic import BaseModel, Field

class createCustomer(BaseModel):
    name: str = Field(min_length=1)
    category: str
    address: str
    opening_balance: int

class customerData(BaseModel):
    id: int
    name: str
    category: str
    address: str
    balance: int
    
class customerResponse(BaseModel):
    status: int = 201
    data: customerData