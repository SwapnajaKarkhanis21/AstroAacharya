from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class AssistantQuery(BaseModel):
    query: str
    language: str = "en"


class AssistantResponse(BaseModel):
    response: str
    intent: Optional[str] = None
    confidence: Optional[float] = None


class AssistantLogResponse(BaseModel):
    id: int
    user_id: int
    query: str
    response: str
    intent: Optional[str]
    language: str
    created_at: datetime

    class Config:
        from_attributes = True
