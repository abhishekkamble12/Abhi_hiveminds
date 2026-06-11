from typing import Optional, List, Dict, Any
from datetime import datetime
from app.schemas.user import BaseSchema

class WebVitalsResponse(BaseSchema):
    lcp: float
    fid: float
    cls: float
    fcp: float
    ttfb: float

class LighthouseResponse(BaseSchema):
    performance: int
    accessibility: int
    best_practices: int
    seo: int
    pwa: int

class PerformanceSummaryResponse(BaseSchema):
    web_vitals: WebVitalsResponse
    lighthouse: LighthouseResponse
    system_health: Dict[str, Any]
    uptime_percentage: float
    last_updated: datetime

class PerformanceMetricCreate(BaseSchema):
    metric_type: str
    value: float

class PerformanceMetricResponse(BaseSchema):
    id: int
    metric_type: str
    value: float
    measured_at: datetime

class SystemMetricCreate(BaseSchema):
    cpu_usage: float
    memory_usage: float
    disk_usage: float
    network_latency: float

class SystemMetricResponse(BaseSchema):
    id: int
    cpu_usage: float
    memory_usage: float
    disk_usage: float
    network_latency: float
    measured_at: datetime
