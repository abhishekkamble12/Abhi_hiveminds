from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Helmet(Base):
    __tablename__ = "helmets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    color = Column(String, nullable=True)
    accent = Column(String, nullable=True)
    season = Column(String, nullable=True)
    is_featured = Column(Boolean, default=False)
    is_championship_helmet = Column(Boolean, default=False)
    races_used = Column(Integer, default=0)
    wins_with_helmet = Column(Integer, default=0)
    weight = Column(Float, nullable=True)  # in kg
    created_at = Column(DateTime, default=datetime.utcnow)

    designs = relationship("HelmetDesign", back_populates="helmet", cascade="all, delete-orphan")

class HelmetDesign(Base):
    __tablename__ = "helmet_designs"

    id = Column(Integer, primary_key=True, index=True)
    helmet_id = Column(Integer, ForeignKey("helmets.id", ondelete="CASCADE"), nullable=False)
    name = Column(String, nullable=True)
    design_type = Column(String, nullable=True)
    layer_order = Column(Integer, default=0)
    image_path = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    helmet = relationship("Helmet", back_populates="designs")
