from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from datetime import datetime
from app.core.database import Base

class Content(Base):
    __tablename__ = "content_items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(Text, nullable=True)
    content_type = Column(String, index=True, nullable=True)  # article, video, etc.
    category = Column(String, index=True, nullable=True)
    status = Column(String, default="draft")  # draft, published
    is_featured = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    published_at = Column(DateTime, nullable=True)

class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    campaign_type = Column(String, index=True, nullable=True)
    status = Column(String, default="active")  # active, completed
    is_featured = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class SocialPost(Base):
    __tablename__ = "social_posts_racing"  # renamed to avoid collision with GeneratedPost

    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String, index=True, nullable=False)  # twitter, instagram, linkedin
    post_type = Column(String, nullable=True)
    content = Column(Text, nullable=False)
    likes_count = Column(Integer, default=0)
    comments_count = Column(Integer, default=0)
    shares_count = Column(Integer, default=0)
    views_count = Column(Integer, default=0)
    is_featured = Column(Boolean, default=False)
    posted_at = Column(DateTime, default=datetime.utcnow, index=True)
