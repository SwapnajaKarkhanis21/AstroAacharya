"""General report metadata model for Astro Aacharya."""

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from backend.app.database import Base


class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    report_code = Column(String(32), unique=True, index=True, nullable=False)
    report_type = Column(String(30), nullable=False, default="combined")
    status = Column(String(30), nullable=False, default="pending_payment")
    pdf_path = Column(String(500), nullable=True)
    language = Column(String(10), nullable=False, default="en")
    summary = Column(Text, nullable=True)
    report_data = Column(Text, nullable=True)
    download_count = Column(Integer, default=0)
    assigned_expert_id = Column(Integer, ForeignKey("experts.id"), nullable=True)
    expert_status = Column(String(30), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
