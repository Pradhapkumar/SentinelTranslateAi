"""
Pydantic Schemas — OCR Module
"""

from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class BoundingBox(BaseModel):
    x: int = Field(..., description="Left edge X coordinate")
    y: int = Field(..., description="Top edge Y coordinate")
    width: int = Field(..., description="Width in pixels")
    height: int = Field(..., description="Height in pixels")


class OCRWord(BaseModel):
    text: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    bbox: BoundingBox
    page: int = Field(default=1)


class OCRParagraph(BaseModel):
    text: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    bbox: BoundingBox
    word_count: int


class OCRPageResult(BaseModel):
    page_number: int
    text: str
    words: list[OCRWord] = Field(default_factory=list)
    paragraphs: list[OCRParagraph] = Field(default_factory=list)
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    word_count: int = Field(default=0)


class OCRResult(BaseModel):
    pages: list[OCRPageResult]
    full_text: str
    total_words: int
    avg_confidence: float = Field(..., ge=0.0, le=1.0)
    processing_time_ms: float
    needs_review: bool = Field(default=False, description="True if confidence < 90%")
    page_count: int

    @property
    def confidence_percent(self) -> float:
        return round(self.avg_confidence * 100, 2)


class OCRRequest(BaseModel):
    job_id: str = Field(..., description="Job ID from /upload endpoint")
    preprocess: bool = Field(default=True, description="Apply image preprocessing")


class OCRSandboxResponse(BaseModel):
    """Editable OCR result for frontend sandbox editing."""
    job_id: str
    pages: list[OCRPageResult]
    full_text: str
    avg_confidence: float
    needs_review: bool
    editable: bool = True
    processing_time_ms: float
