"""Payment model — UPI screenshot verification and report settlement."""

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Float, Integer, String, Text
from backend.app.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=False)
    screenshot_path = Column(String(500), nullable=True)
    amount = Column(Float, nullable=False, default=0.0)
    payment_method = Column(String(50), nullable=False, default="upi")
    upi_transaction_reference = Column(String(200), nullable=True)
    status = Column(String(20), nullable=False, default="pending")
    admin_note = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    verified_at = Column(DateTime, nullable=True)
