"""User model definition for Astro Aacharya."""

from datetime import datetime
from sqlalchemy import Column, Date, DateTime, Integer, String, Boolean, Date
from backend.app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, index=True, nullable=True)
    phone = Column(String(20), unique=True, index=True, nullable=True)
    hashed_password = Column(String(300), nullable=True)
    date_of_birth = Column(Date, nullable=False)
    birth_time = Column(String(50), nullable=False)
    birth_place = Column(String(200), nullable=False)
    language = Column(String(10), nullable=False, default="en")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)
