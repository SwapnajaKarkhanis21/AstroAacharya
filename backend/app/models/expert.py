"""Expert model and expert-related artifacts for Astro Aacharya."""

from datetime import datetime
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from backend.app.database import Base


class Expert(Base):
    __tablename__ = "experts"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    full_name = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, nullable=True)
    phone = Column(String(20), nullable=True)
    hashed_password = Column(String(300), nullable=False)
    role = Column(String(30), nullable=False, default="numerologist")
    specialization = Column(String(300), nullable=True)
    bio = Column(Text, nullable=True)
    experience_years = Column(Integer, nullable=True)
    profile_pic = Column(String(500), nullable=True)
    languages = Column(String(200), nullable=True)
    is_active = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime, nullable=True)
    total_earnings = Column(Float, default=0.0)
    total_consultations = Column(Integer, default=0)


class ExpertNote(Base):
    __tablename__ = "expert_notes"

    id = Column(Integer, primary_key=True, index=True)
    expert_id = Column(Integer, ForeignKey("experts.id"), nullable=False)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=False)
    note_type = Column(String(30), nullable=False, default="general")
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ExpertUpload(Base):
    __tablename__ = "expert_uploads"

    id = Column(Integer, primary_key=True, index=True)
    expert_id = Column(Integer, ForeignKey("experts.id"), nullable=False)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=False)
    filename = Column(String(300), nullable=False)
    file_path = Column(String(500), nullable=False)
    description = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class ExpertConsultation(Base):
    __tablename__ = "expert_consultations"

    id = Column(Integer, primary_key=True, index=True)
    expert_id = Column(Integer, ForeignKey("experts.id"), nullable=False)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    consultation_date = Column(DateTime, nullable=False)
    duration_minutes = Column(Integer, default=30)
    mode = Column(String(50), nullable=False, default="online")
    status = Column(String(50), nullable=False, default="scheduled")
    notes = Column(Text, nullable=True)
    fee = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
