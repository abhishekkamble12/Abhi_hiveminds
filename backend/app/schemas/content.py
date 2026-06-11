from typing import Optional, List
from datetime import datetime
from app.schemas.user import BaseSchema

class ContentCreate(BaseSchema):
    title: str
    body: Optional[str] = None
    content_type: Optional[str] = None
    category: Optional[str] = None
    status: str = "draft"
    is_featured: bool = False

class ContentUpdate(BaseSchema):
    title: Optional[str] = None
    body: Optional[str] = None
    content_type: Optional[str] = None
    category: Optional[str] = None
    status: Optional[str] = None
    is_featured: Optional[bool] = None

class ContentResponse(BaseSchema):
    id: int
    title: str
    body: Optional[str] = None
    content_type: Optional[str] = None
    category: Optional[str] = None
    status: str
    is_featured: bool
    created_at: datetime
    published_at: Optional[datetime] = None

class CampaignCreate(BaseSchema):
    name: str
    description: Optional[str] = None
    campaign_type: Optional[str] = None
    status: str = "active"
    is_featured: bool = False

class CampaignResponse(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    campaign_type: Optional[str] = None
    status: str
    is_featured: bool
    created_at: datetime

class SocialPostCreate(BaseSchema):
    platform: str
    post_type: Optional[str] = None
    content: str
    likes_count: int = 0
    comments_count: int = 0
    shares_count: int = 0
    views_count: int = 0
    is_featured: bool = False

class SocialPostResponse(BaseSchema):
    id: int
    platform: str
    post_type: Optional[str] = None
    content: str
    likes_count: int
    comments_count: int
    shares_count: int
    views_count: int
    is_featured: bool
    posted_at: datetime
