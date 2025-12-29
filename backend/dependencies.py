from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jwt import PyJWTError
import jwt
from database import get_db
from schemas import User
from utils import SECRET_KEY, ALGORITHM
from models import UserInDB

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except PyJWTError:
        raise credentials_exception
    user = db.query(User).filter(User.username == username).first()
    if user is None:
        raise credentials_exception
    return UserInDB.from_orm(user)  

def get_current_admin(current_user: UserInDB = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return current_user

def get_current_franchise(current_user: UserInDB = Depends(get_current_user)):
    if current_user.role != "franchise":
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return current_user

def get_current_courier(current_user: UserInDB = Depends(get_current_user)):
    if current_user.role != "courier":
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return current_user