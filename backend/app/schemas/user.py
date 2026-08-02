from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=200)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    date_of_birth: date
    birth_time: str = Field(..., min_length=1, max_length=20)
    birth_place: str = Field(..., min_length=2, max_length=200)


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: Optional[str]
    phone: Optional[str]
    date_of_birth: date
    birth_time: str
    birth_place: str
    language: Optional[str] = None
    is_active: bool = True
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    birth_time: Optional[str] = None
    birth_place: Optional[str] = None
    language: Optional[str] = None
