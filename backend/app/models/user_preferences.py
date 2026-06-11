from sqlalchemy import Column, Integer, JSON, DateTime, ForeignKey
from datetime import datetime
from app.core.database import Base

class UserPreferences(Base):
    __tablename__ = "user_preferences"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    keywords = Column(JSON, default=list)  # ["AI", "Formula 1"]
    categories = Column(JSON, default=list)  # ["Sports", "Technology"]
    preferred_sources = Column(JSON, default=list)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
