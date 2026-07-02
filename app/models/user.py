from sqlalchemy import Column, Integer, String, DateTime
from app.models.base import Base
from datetime import datetime


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), nullable=False, unique=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    phone = Column(String(50))
    password = Column(String(255), nullable=False)
    created_at = Column(DateTime, nullable= False, default=datetime.now())
    updated_at = Column(DateTime, nullable= False, default=datetime.now(), onupdate=datetime.now())