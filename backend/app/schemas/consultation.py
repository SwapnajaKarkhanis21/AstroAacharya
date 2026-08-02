from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ConsultationCreate(BaseModel):
    expert_id: int
    preferred_date: str
    preferred_time: str
    notes: Optional[str] = None


class ConsultationResponse(BaseModel):
    id: int
    user_id: int
    expert_id: int
    preferred_date: str
    preferred_time: str
    status: str
    notes: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ConsultationUpdate(BaseModel):
    status: Optional[str] = None
    scheduled_date: Optional[str] = None
    scheduled_time: Optional[str] = None
    expert_notes: Optional[str] = None
    rejection_reason: Optional[str] = None


class ConsultationListResponse(BaseModel):
    consultations: list[ConsultationResponse]
    total: int
