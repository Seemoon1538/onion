from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas import Product, Packaging
from models import ProductCreate, PackagingCreate, UserInDB
from dependencies import get_current_admin

router = APIRouter()

@router.post("/add", response_model=Product)
def add_product(product: ProductCreate, db: Session = Depends(get_db), current_user: UserInDB = Depends(get_current_admin)):
    new_product = Product(name=product.name, created_by=current_user.id)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@router.post("/packaging/add", response_model=Packaging)
def add_packaging(packaging: PackagingCreate, db: Session = Depends(get_db), current_user: UserInDB = Depends(get_current_admin)):
    new_packaging = Packaging(**packaging.dict())
    db.add(new_packaging)
    db.commit()
    db.refresh(new_packaging)
    return new_packaging