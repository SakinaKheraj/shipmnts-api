from fastapi import APIRouter, Depends, HTTPException, status

from sqlalchemy.orm import Session
from app.database import get_db
from app.models.customer import Customer
# from app.models import customer, items, invoice, item
from app.schemas.customer import createCustomer, customerResponse

router = APIRouter(
    prefix="/customer",
    tags=["Customer"]
)

@router.post(
    "",
    response_model=customerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_customer(
    payload: createCustomer,
    db: Session = Depends(get_db)
):
    exisiting = db.query(customer).filter(
        customer.name == payload.name
    ).first()

    if exisiting:
        raise HTTPException(
            status_code=409,
            detail="name already exists"
        )
    
    customers = Customer(
        id= int,
        name= payload.name,
        address= payload.address,
        balance= payload.opening_balance
    )

    db.add(customers)
    db.commit()
    db.refresh(customers)

    return customers

