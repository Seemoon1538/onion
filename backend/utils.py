from typing import Optional
import jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from fastapi.responses import StreamingResponse
from io import BytesIO

SECRET_KEY = "your_secret_key"  # Заменить 
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def calculate_franchise(sales: list, packagings: dict):
    total = sum(s.quantity_sold * packagings[s.product_id].price for s in sales)
    percent = packagings[sales[0].product_id].percent_franchise 
    payout = total * (1 - percent / 100)
    text = f"Total sales: {total}, Percent: {percent}%, Payout: {payout}"
    return text, payout

def calculate_courier(supplies: list, sales: list, packagings: dict):  
    issued = sum(s.quantity_issued for s in supplies)
    packaged = sum(s.quantity_sold for s in sales) 
    remainder = issued - packaged
    price = packagings[supplies[0].product_id].price
    payout = remainder * price
    text = f"Issued: {issued}, Packaged: {packaged}, Remainder: {remainder}, Payout: {payout}"
    return text, payout


def export_text(report_text: str):
    return report_text

def export_pdf(report_text: str):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    c.drawString(100, 750, report_text)
    c.save()
    buffer.seek(0)
    return StreamingResponse(buffer, media_type="application/pdf")