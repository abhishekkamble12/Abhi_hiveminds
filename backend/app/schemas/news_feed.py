from typing import Optional, List, Dict, Any, Union
from datetime import datetime
from app.schemas.user import BaseSchema

class ArticleCreate(BaseSchema):
    title: str
    body: str
    source: Optional[str] = None
    source_url: Optional[str] = None
    category: Optional[str] = None
    author: Optional[str] = None
    published_date: Optional[datetime] = None

class ArticleResponse(BaseSchema):
    id: int
    title: str
    body: str
    source: Optional[str] = None
    source_url: Optional[str] = None
    category: Optional[str] = None
    author: Optional[str] = None
    published_date: Optional[datetime] = None
    ingested_at: datetime

class FeedItemResponse(BaseSchema):
    id: int
    article: ArticleResponse
    relevance_score: float

class UserBehaviorCreate(BaseSchema):
    article_id: int
    action: str  # click, read, like, share
    read_time: int = 0
    scroll_depth: float = 0.0

class RealNewsItemResponse(BaseSchema):
    id: Union[int, str]
    title: str
    description: Optional[str] = None
    content: Optional[str] = None
    url: str
    source: str
    image_url: Optional[str] = None
    published_at: Optional[str] = None
    author: Optional[str] = None
    keyword: Optional[str] = None
    category: Optional[str] = "General"
    trending: bool = False
    summary: Optional[str] = None
    relevance_score: float = 0.0

class UserPreferencesCreate(BaseSchema):
    keywords: List[str] = []
    categories: List[str] = []
    preferred_sources: List[str] = []

class UserPreferencesUpdate(BaseSchema):
    keywords: Optional[List[str]] = None
    categories: Optional[List[str]] = None
    preferred_sources: Optional[List[str]] = None

class UserPreferencesResponse(BaseSchema):
    id: int
    user_id: int
    keywords: List[str]
    categories: List[str]
    preferred_sources: List[str]
    created_at: datetime
    updated_at: datetime

class NewsSummaryRequest(BaseSchema):
    article_url: str
    article_title: str
    article_content: str

class NewsSummaryResponse(BaseSchema):
    original_content: str
    summary: str
    summary_length: int
    original_length: int
    compression_ratio: float
