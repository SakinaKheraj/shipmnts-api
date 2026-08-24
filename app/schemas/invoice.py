from datetime import date
from typing import List

from pydantic import BaseModel, Field

class createInvoice(BaseModel):
    id: str = Field(min_length=1)
    customer_id: str
    date: date
    items: List
