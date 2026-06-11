from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.core.database import Base

class PerformanceMetric(Base):
    __tablename__ = "performance_metrics"

    id = Column(Integer, primary_key=True, index=True)
    metric_type = Column(String, index=True, nullable=False)  # e.g. "lcp", "fid", "cls"
    value = Column(Float, nullable=False)
    measured_at = Column(DateTime, default=datetime.utcnow, index=True)

class SystemMetric(Base):
    __tablename__ = "system_metrics"

    id = Column(Integer, primary_key=True, index=True)
    cpu_usage = Column(Float, default=0.0)
    memory_usage = Column(Float, default=0.0)
    disk_usage = Column(Float, default=0.0)
    network_latency = Column(Float, default=0.0)
    measured_at = Column(DateTime, default=datetime.utcnow, index=True)
