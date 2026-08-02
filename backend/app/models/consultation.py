"""Consultation booking model for Astro Aacharya.

User-initiated consultation requests:
  - User picks an expert and optionally links a report
  - Fixed fee: ₹1000 per 1-hour session
  - User uploads UPI payment screenshot
  - Expert accepts or declines the booking
  - Status flow: pending_payment → payment_submitted → accepted → completed
                                                      → declined
"""

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, Float
from backend.app.database import Base


class Consultation(Base):
    __tablename__ = "consultations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    expert_id = Column(Integer, ForeignKey("experts.id"), nullable=False)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=True)  # optional: which report doubts are about

    # Booking details
    preferred_date = Column(String(20), nullable=False)         # e.g. "2026-08-15"
    preferred_time = Column(String(10), nullable=False)         # e.g. "10:30"
    duration_minutes = Column(Integer, default=60)              # fixed 60 min
    mode = Column(String(30), nullable=False, default="online") # online | call | chat
    user_notes = Column(Text, nullable=True)                    # user's doubt / question
    fee = Column(Float, nullable=False, default=1000.0)         # ₹1000 per hour

    # Payment
    payment_screenshot = Column(String(500), nullable=True)
    payment_txn_ref = Column(String(200), nullable=True)
    payment_status = Column(String(30), nullable=False, default="pending")  # pending | submitted | verified

    # Consultation status
    # pending_payment → payment_submitted → accepted → completed
    #                                      → declined
    status = Column(String(30), nullable=False, default="pending_payment")

    # Expert response
    expert_notes = Column(Text, nullable=True)     # expert's reply / notes
    rejection_reason = Column(Text, nullable=True)
    scheduled_at = Column(DateTime, nullable=True) # confirmed datetime by expert

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
