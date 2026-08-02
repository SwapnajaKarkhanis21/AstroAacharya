from typing import Optional
from pydantic import BaseModel, EmailStr


class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    password: str
    date_of_birth: str
    birth_time: str
    birth_place: str
    language: Optional[str] = "en"


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    user_id: int
    full_name: str


class AdminLogin(BaseModel):
    username: str
    password: str


class ExpertLogin(BaseModel):
    username: str
    password: str
