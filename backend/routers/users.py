from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import User
from models import UserCreate, UserInDB
from utils import get_password_hash
from dependencies import get_current_admin

router = APIRouter()

@router.post("/create", response_model=UserInDB)
def create_user(user: UserCreate, db: Session = Depends(get_db), current_user: UserInDB = Depends(get_current_admin)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed_password = get_password_hash(user.password)
    new_user = User(username=user.username, password_hash=hashed_password, role=user.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return UserInDB.from_orm(new_user) 