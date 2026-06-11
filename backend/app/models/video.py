from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, default=1)
    title = Column(String, nullable=True)  # to support title parameter
    filename = Column(String, nullable=True)
    file_url = Column(String, nullable=True)  # to support file_url
    duration = Column(Float, default=0.0)
    processing_status = Column(String, default="uploaded")  # to support processing_status
    uploaded_at = Column(DateTime, default=datetime.utcnow)

    scenes = relationship("Scene", back_populates="video", cascade="all, delete-orphan")
    captions = relationship("Caption", back_populates="video", cascade="all, delete-orphan")
    thumbnails = relationship("Thumbnail", back_populates="video", cascade="all, delete-orphan")
    exports = relationship("Export", back_populates="video", cascade="all, delete-orphan")

class Scene(Base):
    __tablename__ = "scenes"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id", ondelete="CASCADE"), nullable=False)
    start_time = Column(Float, nullable=False)
    end_time = Column(Float, nullable=False)
    scene_type = Column(String, nullable=True)  # cut, transition, etc.
    confidence = Column(Float, default=1.0)      # AI confidence
    description = Column(String, nullable=True)
    score = Column(Float, default=0.0)  # Engagement score

    video = relationship("Video", back_populates="scenes")

class Caption(Base):
    __tablename__ = "captions"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id", ondelete="CASCADE"), nullable=False)
    start_time = Column(Float, nullable=False)
    end_time = Column(Float, nullable=False)
    text = Column(Text, nullable=False)
    speaker = Column(String, nullable=True)
    language = Column(String, default="en")

    video = relationship("Video", back_populates="captions")

class Thumbnail(Base):
    __tablename__ = "thumbnails"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id", ondelete="CASCADE"), nullable=False)
    image_url = Column(String, nullable=False)
    timestamp = Column(Float, default=0.0)
    score = Column(Float, default=0.0)  # Engagement score
    is_selected = Column(Boolean, default=False)

    video = relationship("Video", back_populates="thumbnails")

class Export(Base):
    __tablename__ = "exports"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id", ondelete="CASCADE"), nullable=False)
    platform = Column(String, nullable=False)  # instagram, tiktok, youtube
    format = Column(String, default="mp4")
    status = Column(String, default="pending")  # pending, exporting, completed
    download_url = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    video = relationship("Video", back_populates="exports")
