from typing import Optional, List
from datetime import datetime
from app.schemas.user import BaseSchema

class RaceCreate(BaseSchema):
    name: str
    circuit: str
    race_date: datetime
    season: int
    round_number: int
    is_completed: bool = False

class RaceUpdate(BaseSchema):
    name: Optional[str] = None
    circuit: Optional[str] = None
    race_date: Optional[datetime] = None
    season: Optional[int] = None
    round_number: Optional[int] = None
    is_completed: Optional[bool] = None

class RaceResponse(BaseSchema):
    id: int
    name: str
    circuit: str
    race_date: datetime
    season: int
    round_number: int
    is_completed: bool
    created_at: datetime

class RaceResultCreate(BaseSchema):
    driver_name: str
    starting_position: Optional[int] = None
    position: int
    points: float = 0.0
    fastest_lap: bool = False
    podium_finish: bool = False

class RaceResultResponse(BaseSchema):
    id: int
    race_id: int
    driver_name: str
    starting_position: Optional[int] = None
    position: int
    points: float
    fastest_lap: bool
    podium_finish: bool
    created_at: datetime

class LapTimeCreate(BaseSchema):
    driver_name: str
    lap_number: int
    lap_time_seconds: float

class LapTimeResponse(BaseSchema):
    id: int
    race_id: int
    driver_name: str
    lap_number: int
    lap_time_seconds: float
    created_at: datetime
