from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.core.database import Base

class EngagementMetric(Base):
    __tablename__ = "engagement_metrics"

    id = Column(Integer, primary_key=True, index=True)
    brand_id = Column(Integer, ForeignKey("brands.id", ondelete="CASCADE"), nullable=False)
    post_id = Column(Integer, ForeignKey("generated_posts.id", ondelete="CASCADE"), nullable=False)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    impressions = Column(Integer, default=0)
    click_through_rate = Column(Float, default=0.0)
    sentiment = Column(String, default="neutral")
