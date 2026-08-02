from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ReportCreate(BaseModel):
    full_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    date_of_birth: str
    birth_time: str
    birth_place: str
    report_type: str = "combined"  # "combined" | "numerology" | "astrology"
    language: Optional[str] = "en"


class ReportResponse(BaseModel):
    id: int
    report_code: str
    status: str
    report_type: str
    pdf_path: Optional[str]
    message: str

    class Config:
        from_attributes = True


class ReportStatusResponse(BaseModel):
    report_code: str
    status: str
    report_type: str
    language: str
    full_name: str
    pdf_url: Optional[str]
    created_at: datetime
    message: str
