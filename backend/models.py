from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    username: str
    role: str  

class UserCreate(UserBase):
    password: str

class UserInDB(UserBase):
    id: int

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class Login(BaseModel):
    username: str
    password: str

class ProductBase(BaseModel):
    name: str

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    created_by: int

    class Config:
        orm_mode = True

class PackagingBase(BaseModel):
    product_id: int
    size: float
    price: float
    percent_franchise: float

class PackagingCreate(PackagingBase):
    pass

class Packaging(PackagingBase):
    id: int

    class Config:
        orm_mode = True

class SupplyBase(BaseModel):
    product_id: int
    quantity_issued: float
    courier_id: int

class SupplyCreate(SupplyBase):
    pass

class Supply(SupplyBase):
    id: int
    date: str  

    class Config:
        orm_mode = True

class SaleBase(BaseModel):
    product_id: int
    quantity_sold: float
    franchise_id: int

class SaleCreate(SaleBase):
    pass

class Sale(SaleBase):
    id: int
    date: str

    class Config:
        orm_mode = True

class ReportBase(BaseModel):
    user_id: int
    type: str  
    text: str

class ReportCreate(ReportBase):
    pass

class Report(ReportBase):
    id: int
    timestamp: str

    class Config:
        orm_mode = True