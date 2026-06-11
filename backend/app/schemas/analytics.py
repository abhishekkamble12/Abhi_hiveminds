from typing import Optional, List, Dict, Any
from datetime import datetime
from app.schemas.user import BaseSchema

class AnalyticsEvent(BaseSchema):
    event_name: str
    event_type: str
    session_id: str
    page_url: Optional[str] = None
    properties: Dict[str, Any] = {}
    event_timestamp: datetime = datetime.utcnow()

class AnalyticsEventResponse(BaseSchema):
    id: int
    event_name: str
    event_type: str
    session_id: str
    page_url: Optional[str] = None
    properties: Dict[str, Any]
    event_timestamp: datetime

class UserSessionCreate(BaseSchema):
    session_id: str
    user_id: Optional[int] = None
    duration: float = 0.0
    bounce_rate: float = 0.0
    referrer: Optional[str] = None
    device_type: Optional[str] = None
    browser: Optional[str] = None
    country: Optional[str] = None

class UserSessionResponse(BaseSchema):
    id: int
    session_id: str
    user_id: Optional[int] = None
    duration: float
    bounce_rate: float
    referrer: Optional[str] = None
    device_type: Optional[str] = None
    browser: Optional[str] = None
    country: Optional[str] = None
    created_at: datetime

class AnalyticsSummary(BaseSchema):
    total_sessions: int
    total_page_views: int
    unique_visitors: int
    bounce_rate: float
    avg_session_duration: float
    top_pages: List[Dict[str, Any]]
    top_referrers: List[Dict[str, Any]]
    device_breakdown: Dict[str, int]
    browser_breakdown: Dict[str, int]
    country_breakdown: Dict[str, int]

class RealTimeAnalytics(BaseSchema):
    active_users: int
    current_page_views: int
    top_active_pages: List[Dict[str, Any]]
    recent_events: List[Dict[str, Any]]
    performance_metrics: Dict[str, Any]
    timestamp: datetime
