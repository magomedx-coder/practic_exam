from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class UserOut(BaseModel):
    id: int
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


class LoginIn(BaseModel):
    email: EmailStr
    password: str
    


class ProductCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str = ""
    price: Decimal = Field(gt=0)
    

class ProductOut(BaseModel):
    id: int
    title: str
    description: str
    price: Decimal
    model_config = ConfigDict(from_attributes=True)
    

class OrderItemOut(BaseModel):
    id: int
    product_id: int
    title_snapshot: str
    price_snapshot: Decimal
    quantity: int

    model_config = ConfigDict(from_attributes=True)


class OrderOut(BaseModel):
    id: int
    total: Decimal
    created_at: datetime
    items: list[OrderItemOut] = []

    model_config = ConfigDict(from_attributes=True)