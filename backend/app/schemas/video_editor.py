from typing import Optional, List
from datetime import datetime
from app.schemas.user import BaseSchema

class VideoResponse(BaseSchema):
    id: int
    user_id: int
    title: Optional[str] = None
    filename: Optional[str] = None
    file_url: Optional[str] = None
    duration: float
    processing_status: str
    uploaded_at: datetime

class SceneResponse(BaseSchema):
    id: int
    video_id: int
    start_time: float
    end_time: float
    scene_type: Optional[str] = None
    confidence: float
    description: Optional[str] = None
    score: float

class CaptionResponse(BaseSchema):
    id: int
    video_id: int
    start_time: float
    end_time: float
    text: str
    speaker: Optional[str] = None
    language: str

class ExportPreset(BaseSchema):
    platform: str
    aspect_ratio: str
    resolution: str

class ExportRequest(BaseSchema):
    preset: ExportPreset
    apply_captions: bool = True
