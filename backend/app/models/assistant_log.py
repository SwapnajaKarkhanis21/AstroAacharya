"""Assistant interaction log model."""

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from backend.app.database import Base


class AssistantLog(Base):
    __tablename__ = "assistant_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    expert_id = Column(Integer, ForeignKey("experts.id"), nullable=True)
    role = Column(String(30), nullable=False)
    intent = Column(String(100), nullable=True)
    query = Column(Text, nullable=False)
    response = Column(Text, nullable=False)
    source = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
