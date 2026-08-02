"""Numerology report detail model for Astro Aacharya."""

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, JSON
from backend.app.database import Base


class NumerologyReport(Base):
    __tablename__ = "numerology_reports"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=False)
    life_path = Column(Integer, nullable=False)
    destiny = Column(Integer, nullable=False)
    soul = Column(Integer, nullable=False)
    personality = Column(Integer, nullable=False)
    birthday = Column(Integer, nullable=False)
    maturity = Column(Integer, nullable=False)
    master_numbers = Column(String(100), nullable=True)
    karmic_debt_numbers = Column(String(100), nullable=True)
    loshu_grid = Column(JSON, nullable=True)
    missing_numbers = Column(String(100), nullable=True)
    repeated_numbers = Column(JSON, nullable=True)
    strengths = Column(Text, nullable=True)
    weaknesses = Column(Text, nullable=True)
    talents = Column(Text, nullable=True)
    growth_areas = Column(Text, nullable=True)
    personal_year = Column(Integer, nullable=True)
    universal_year = Column(Integer, nullable=True)
    lucky_numbers = Column(String(200), nullable=True)
    lucky_colors = Column(String(200), nullable=True)
    lucky_days = Column(String(200), nullable=True)
    gemstones = Column(Text, nullable=True)
    chakra_guidance = Column(Text, nullable=True)
    language = Column(String(10), nullable=False, default="en")
    report_data = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
