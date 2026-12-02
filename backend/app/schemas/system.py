"""
Pydantic Schemas — System Module
"""

from pydantic import BaseModel, Field
from typing import Optional


class ServiceStatus(BaseModel):
    name: str
    status: str = Field(..., description="online | offline | degraded")
    details: Optional[str] = None


class SystemHealthResponse(BaseModel):
    status: str = "healthy"
    cpu_percent: float
    ram_percent: float
    ram_used_gb: float
    ram_total_gb: float
    disk_percent: float
    disk_used_gb: float
    disk_total_gb: float
    services: list[ServiceStatus]
    uptime_seconds: float


class ModelInfo(BaseModel):
    name: str
    model_id: str
    type: str = Field(..., description="primary | fallback | ocr | language | ner")
    status: str
    details: Optional[str] = None


class SystemModelsResponse(BaseModel):
    status: str = "success"
    models: list[ModelInfo]
    total_loaded: int
    total_available: int


class PerformanceMetrics(BaseModel):
    avg_ocr_time_ms: Optional[float] = None
    avg_lang_detect_time_ms: Optional[float] = None
    avg_translation_time_ms: Optional[float] = None
    avg_total_time_ms: Optional[float] = None
    total_documents_processed: int = 0
    successful_translations: int = 0
    failed_translations: int = 0
    cache_hit_rate: float = 0.0


class SystemPerformanceResponse(BaseModel):
    status: str = "success"
    metrics: PerformanceMetrics


class CacheStatsResponse(BaseModel):
    status: str = "success"
    total_entries: int
    total_hits: int
    by_language: dict[str, int]
    cache_size_estimate_kb: float = 0.0
