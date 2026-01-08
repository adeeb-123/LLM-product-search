from pydantic import BaseModel
from uuid import UUID
from decimal import Decimal

class ProductCreate(BaseModel):
    title: str
    description: str
    category: str
    brand: str
    price: Decimal
    currency: str = "INR"

class ProductResponse(BaseModel):
    id: UUID
    title: str
    description: str
    category: str
    brand: str
    price: Decimal
    currency: str
    in_stock: bool
    rating: float

    class Config:
        from_attributes = True
