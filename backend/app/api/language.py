"""
Language Detection API — /api/v1/detect-language
==================================================
Standalone language detection for arbitrary text.
"""

from fastapi import APIRouter
from app.schemas.language import LanguageDetectRequest, LanguageDetectResponse
from app.language.detector import LanguageDetector

router = APIRouter()


@router.post(
    "/detect-language",
    response_model=LanguageDetectResponse,
    summary="Detect language of input text",
)
async def detect_language(request: LanguageDetectRequest) -> LanguageDetectResponse:
    """
    Detect the language of input text using FastText (primary) or
    Unicode codepoint analysis (fallback).

    Returns:
    - FLORES-200 language code
    - Human-readable language name
    - Confidence score
    - Script type (Devanagari / Sinhala / Latin / etc.)
    - Whether this language is supported for translation
    """
    detector = LanguageDetector.get_instance()
    result = detector.detect(request.text)
    return LanguageDetectResponse(result=result)
