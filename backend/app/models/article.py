from sqlalchemy import Column, Integer, String, Text, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    source = Column(String, nullable=True)
    source_url = Column(String, nullable=True)
    category = Column(String, nullable=True)
    author = Column(String, nullable=True)
    published_date = Column(DateTime, nullable=True)
    ingested_at = Column(DateTime, default=datetime.utcnow)

    tags = relationship("ArticleTag", back_populates="article", cascade="all, delete-orphan")

class ArticleTag(Base):
    __tablename__ = "article_tags"

    id = Column(Integer, primary_key=True, index=True)
    article_id = Column(Integer, ForeignKey("articles.id", ondelete="CASCADE"), nullable=False)
    tag = Column(String, index=True, nullable=False)
    tag_type = Column(String, nullable=True)  # entity, topic
    confidence = Column(Float, default=1.0)

    article = relationship("Article", back_populates="tags")
