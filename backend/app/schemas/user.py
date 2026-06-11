from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from typing import Optional, List

class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def from_orm(cls, obj):
        return cls.model_validate(obj)

class UserCreate(BaseSchema):
    username: str
    email: EmailStr
    password: str
    full_name: Optional[str] = None
    bio: Optional[str] = None
    location: Optional[str] = None
    website: Optional[str] = None
    instagram_url: Optional[str] = None
    twitter_url: Optional[str] = None
    youtube_url: Optional[str] = None
    twitch_url: Optional[str] = None
    tiktok_url: Optional[str] = None
    newsletter_subscribed: bool = False
    notifications_enabled: bool = True
    theme_preference: str = "dark"

class UserUpdate(BaseSchema):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    bio: Optional[str] = None
    location: Optional[str] = None
    website: Optional[str] = None
    instagram_url: Optional[str] = None
    twitter_url: Optional[str] = None
    youtube_url: Optional[str] = None
    twitch_url: Optional[str] = None
    tiktok_url: Optional[str] = None
    newsletter_subscribed: Optional[bool] = None
    notifications_enabled: Optional[bool] = None
    theme_preference: Optional[str] = None

class UserResponse(BaseSchema):
    id: int
    username: str
    email: EmailStr
    is_active: bool
    full_name: Optional[str] = None
    bio: Optional[str] = None
    location: Optional[str] = None
    website: Optional[str] = None
    instagram_url: Optional[str] = None
    twitter_url: Optional[str] = None
    youtube_url: Optional[str] = None
    twitch_url: Optional[str] = None
    tiktok_url: Optional[str] = None
    newsletter_subscribed: bool
    notifications_enabled: bool
    theme_preference: str
    last_login: Optional[datetime] = None
    created_at: datetime

class Token(BaseSchema):
    access_token: str
    token_type: str
    expires_in: int

class TokenData(BaseSchema):
    username: Optional[str] = None
