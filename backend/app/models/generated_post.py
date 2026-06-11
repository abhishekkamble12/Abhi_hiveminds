from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, JSON, ForeignKey
from datetime import datetime
from app.core.database import Base

class GeneratedPost(Base):
    __tablename__ = "generated_posts"

    id = Column(Integer, primary_key=True, index=True)
    brand_id = Column(Integer, ForeignKey("brands.id", ondelete="CASCADE"), nullable=False)
    platform = Column(String, nullable=False)
    caption = Column(Text, nullable=False)
    hashtags = Column(JSON, default=list)
    cta = Column(String, nullable=True)
    published = Column(Boolean, default=False)
    published_at = Column(DateTime, nullable=True)
    post_id = Column(String, nullable=True)  # Mock external post ID
    created_at = Column(DateTime, default=datetime.utcnow)
