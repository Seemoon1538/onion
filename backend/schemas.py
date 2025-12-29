from sqlalchemy import Column, Integer, String, Float, ForeignKey, Enum as SQLEnum
from sqlalchemy.sql import func
from database import Base
import enum

class Role(enum.Enum):
    admin = "admin"
    franchise = "franchise"
    courier = "courier"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(SQLEnum(Role))

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    created_by = Column(Integer, ForeignKey("users.id"))

class Packaging(Base):
    __tablename__ = "packagings"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    size = Column(Float)
    price = Column(Float)
    percent_franchise = Column(Float)

class Supply(Base):
    __tablename__ = "supplies"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity_issued = Column(Float)
    courier_id = Column(Integer, ForeignKey("users.id"))
    date = Column(String, server_default=func.now())  # Исправить на DateTime в проде

class Sale(Base):
    __tablename__ = "sales"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity_sold = Column(Float)
    franchise_id = Column(Integer, ForeignKey("users.id"))
    date = Column(String, server_default=func.now())

class Report(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    type = Column(String)
    text = Column(String)
    timestamp = Column(String, server_default=func.now())