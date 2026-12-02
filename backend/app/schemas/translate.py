"""
Pydantic Schemas — Translation Module
"""

from typing import Optional
from pydantic import BaseModel, Field


class TranslationResult(BaseModel):
    translated_text: str
    source_lang: str
    target_lang: str
    model_used: str = Field(..., description="IndicTrans2 | NLLB-200 | none")
    quality_score: float = Field(..., ge=0.0, le=1.0)
    vocabulary_terms_applied: list[str] = Field(default_factory=list)
    translation_memory_hit: bool = False
    processing_time_ms: float


class TranslateRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=50000)
    source_lang: str = Field(
        ...,
        description="FLORES-200 code: npi_Deva | sin_Sinh"
    )
    target_lang: str = Field(default="eng_Latn")
    domain: Optional[str] = Field(
        default=None,
        description="Optional domain hint: government | legal | defense | military | tourism | culture | education"
    )


class TranslateFromJobRequest(BaseModel):
    job_id: str = Field(..., description="Job ID from /upload")
    domain: Optional[str] = None


class FullPipelineResponse(BaseModel):
    """Complete response from the /translate endpoint."""
    status: str = "success"
    job_id: str

    # OCR
    ocr_used: bool
    ocr_text: str
    ocr_confidence: Optional[float] = None
    ocr_needs_review: Optional[bool] = None

    # Language detection
    source_language: str
    source_language_code: str
    language_confidence: float

    # Translation
    translated_text: str
    translation_model: str
    translation_quality: float
    translation_memory_hit: bool
    vocabulary_terms: list[str] = Field(default_factory=list)

    # Cultural context
    cultural_notes: list[dict] = Field(default_factory=list)

    # Specialized Term Detection & Explanation
    specialized_terms: dict[str, list[str]] = Field(default_factory=dict)
    term_explanations: list[dict] = Field(default_factory=list)

    # Document Metrics
    pages_processed: int = Field(default=1)
    words_processed: int = Field(default=0)
    message: Optional[str] = Field(default=None)

    # NER
    entities: list[dict] = Field(default_factory=list)

    # Quality
    trust_score: float
    ocr_quality_score: Optional[float] = None

    # Intelligence & XAI
    summary: Optional[dict] = None
    risk_analysis: Optional[dict] = None
    entity_graph: Optional[dict] = None
    insights: list[str] = Field(default_factory=list)
    xai_explanations: Optional[dict] = None

    # Performance
    ocr_time_ms: Optional[float] = None
    lang_detect_time_ms: float
    translation_time_ms: float
    total_time_ms: float

