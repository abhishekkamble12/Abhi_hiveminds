from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from app.core.database import Base

class UserBehavior(Base):
    __tablename__ = "user_behaviors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, default=1)
    article_id = Column(Integer, nullable=False)  # We can optionally link via ForeignKey
    action = Column(String, nullable=False)  # click, read, like, share
    read_time = Column(Integer, default=0)  # in seconds
    scroll_depth = Column(Float, default=0.0)  # 0 to 1
    timestamp = Column(DateTime, default=datetime.utcnow)
