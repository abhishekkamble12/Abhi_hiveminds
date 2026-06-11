from sqlalchemy import Column, Integer, String, DateTime, JSON, Float
from datetime import datetime
from app.core.database import Base

class Analytics(Base):
    __tablename__ = "analytics"

    id = Column(Integer, primary_key=True, index=True)
    event_name = Column(String, index=True, nullable=False)
    event_type = Column(String, index=True, nullable=False)
    session_id = Column(String, nullable=False)
    page_url = Column(String, nullable=True)
    properties = Column(JSON, default=dict)
    event_timestamp = Column(DateTime, default=datetime.utcnow, index=True)

class UserSession(Base):
    __tablename__ = "user_sessions"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, unique=True, index=True, nullable=False)
    user_id = Column(Integer, nullable=True)
    duration = Column(Float, default=0.0)  # session duration in seconds
    bounce_rate = Column(Float, default=0.0)  # bounce rate as float
    referrer = Column(String, nullable=True)
    device_type = Column(String, nullable=True)
    browser = Column(String, nullable=True)
    country = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
