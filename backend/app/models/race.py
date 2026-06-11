from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Race(Base):
    __tablename__ = "races"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    circuit = Column(String, nullable=False)
    race_date = Column(DateTime, nullable=False)
    season = Column(Integer, nullable=False)
    round_number = Column(Integer, nullable=False)
    is_completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    results = relationship("RaceResult", back_populates="race", cascade="all, delete-orphan")
    laps = relationship("LapTime", back_populates="race", cascade="all, delete-orphan")

class RaceResult(Base):
    __tablename__ = "race_results"

    id = Column(Integer, primary_key=True, index=True)
    race_id = Column(Integer, ForeignKey("races.id", ondelete="CASCADE"), nullable=False)
    driver_name = Column(String, nullable=False)
    starting_position = Column(Integer, nullable=True)
    position = Column(Integer, nullable=False)
    points = Column(Float, default=0.0)
    fastest_lap = Column(Boolean, default=False)
    podium_finish = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    race = relationship("Race", back_populates="results")

class LapTime(Base):
    __tablename__ = "lap_times"

    id = Column(Integer, primary_key=True, index=True)
    race_id = Column(Integer, ForeignKey("races.id", ondelete="CASCADE"), nullable=False)
    driver_name = Column(String, nullable=False)
    lap_number = Column(Integer, nullable=False)
    lap_time_seconds = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    race = relationship("Race", back_populates="laps")
