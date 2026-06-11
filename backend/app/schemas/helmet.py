from typing import Optional, List
from datetime import datetime
from app.schemas.user import BaseSchema

class HelmetDesignCreate(BaseSchema):
    name: Optional[str] = None
    design_type: Optional[str] = None
    layer_order: int = 0
    image_path: Optional[str] = None

class HelmetDesignResponse(BaseSchema):
    id: int
    helmet_id: int
    name: Optional[str] = None
    design_type: Optional[str] = None
    layer_order: int
    image_path: Optional[str] = None
    created_at: datetime

class HelmetCreate(BaseSchema):
    name: str
    description: Optional[str] = None
    color: Optional[str] = None
    accent: Optional[str] = None
    season: Optional[str] = None
    is_featured: bool = False
    is_championship_helmet: bool = False
    races_used: int = 0
    wins_with_helmet: int = 0
    weight: Optional[float] = None

class HelmetUpdate(BaseSchema):
    name: Optional[str] = None
    description: Optional[str] = None
    color: Optional[str] = None
    accent: Optional[str] = None
    season: Optional[str] = None
    is_featured: Optional[bool] = None
    is_championship_helmet: Optional[bool] = None
    races_used: Optional[int] = None
    wins_with_helmet: Optional[int] = None
    weight: Optional[float] = None

class HelmetResponse(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    color: Optional[str] = None
    accent: Optional[str] = None
    season: Optional[str] = None
    is_featured: bool
    is_championship_helmet: bool
    races_used: int
    wins_with_helmet: int
    weight: Optional[float] = None
    created_at: datetime
