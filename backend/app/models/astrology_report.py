"""Astrology report detail model for Astro Aacharya."""

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, JSON
from backend.app.database import Base


class AstrologyReport(Base):
    __tablename__ = "astrology_reports"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=False)
    sun_sign = Column(String(50), nullable=False)
    moon_sign = Column(String(50), nullable=True)
    ascendant = Column(String(100), nullable=True)
    planets = Column(JSON, nullable=True)
    houses = Column(JSON, nullable=True)
    yogas = Column(JSON, nullable=True)
    doshas = Column(JSON, nullable=True)
    career_indicators = Column(Text, nullable=True)
    marriage_indicators = Column(Text, nullable=True)
    wealth_indicators = Column(Text, nullable=True)
    spiritual_indicators = Column(Text, nullable=True)
    gemstones = Column(Text, nullable=True)
    mantras = Column(Text, nullable=True)
    remedies = Column(Text, nullable=True)
    current_period = Column(Text, nullable=True)
    five_year_forecast = Column(JSON, nullable=True)
    opportunities = Column(Text, nullable=True)
    challenges = Column(Text, nullable=True)
    final_guidance = Column(Text, nullable=True)
    language = Column(String(10), nullable=False, default="en")
    report_data = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
