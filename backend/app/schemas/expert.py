from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class ExpertBase(BaseModel):
    full_name: str
    email: str
    phone: Optional[str] = None
    specialization: Optional[str] = None
    languages: Optional[List[str]] = None
    bio: Optional[str] = None


class ExpertCreate(ExpertBase):
    username: str
    password: str


class ExpertResponse(ExpertBase):
    id: int
    username: str
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True
