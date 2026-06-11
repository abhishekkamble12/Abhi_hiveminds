from typing import Optional, List, Dict, Any
from datetime import datetime
from app.schemas.user import BaseSchema

class BrandCreate(BaseSchema):
    name: str
    keywords: List[str] = []
    tone: Optional[str] = None
    audience_persona: Dict[str, Any] = {}
    platforms: List[str] = []
    visual_identity: Dict[str, Any] = {}

class BrandResponse(BaseSchema):
    id: int
    user_id: int
    name: str
    keywords: List[str]
    tone: Optional[str] = None
    audience_persona: Dict[str, Any]
    platforms: List[str]
    visual_identity: Dict[str, Any]

class GeneratedPostCreate(BaseSchema):
    brand_id: int
    platform: str
    caption: str
    hashtags: List[str] = []
    cta: Optional[str] = None

class GeneratedPostResponse(BaseSchema):
    id: int
    brand_id: int
    platform: str
    caption: str
    hashtags: List[str]
    cta: Optional[str] = None
    published: bool
    published_at: Optional[datetime] = None
    post_id: Optional[str] = None
    created_at: datetime

class EngagementMetricResponse(BaseSchema):
    id: int
    brand_id: int
    post_id: int
    likes: int
    comments: int
    shares: int
    impressions: int
    click_through_rate: float
    sentiment: str
