"""
Pydantic Schemas — Language Detection Module
"""

from enum import Enum
from pydantic import BaseModel, Field


class ScriptType(str, Enum):
    DEVANAGARI = "Devanagari"
    SINHALA = "Sinhala"
    LATIN = "Latin"
    ARABIC = "Arabic"
    OTHER = "Other"
    UNKNOWN = "Unknown"


class LanguageResult(BaseModel):
    flores_code: str = Field(..., description="FLORES-200 language code")
    language_name: str = Field(..., description="Human-readable language name")
    confidence: float = Field(..., ge=0.0, le=1.0)
    script: ScriptType
    is_supported: bool = Field(..., description="True if translatable by this system")
    detection_method: str = Field(..., description="fasttext | unicode | none")
    processing_time_ms: float

    @property
    def confidence_percent(self) -> float:
        return round(self.confidence * 100, 2)


class LanguageDetectRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000, description="Text to detect language of")


class LanguageDetectResponse(BaseModel):
    status: str = "success"
    result: LanguageResult
