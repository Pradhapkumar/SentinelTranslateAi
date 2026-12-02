"""
OCR Tests — SentinelTranslate AI
"""

import asyncio
import numpy as np
import pytest
from pathlib import Path

from app.ocr.paddle_ocr import OCREngine
from app.schemas.ocr import OCRResult


@pytest.fixture
def ocr_engine():
    return OCREngine.get_instance()


def test_ocr_engine_singleton(ocr_engine):
    """OCR engine should be a singleton."""
    engine2 = OCREngine.get_instance()
    assert ocr_engine is engine2


def test_bounding_box_grouping(ocr_engine):
    """_group_into_paragraphs should group nearby words."""
    from app.schemas.ocr import OCRWord, BoundingBox

    words = [
        OCRWord(text="word1", confidence=0.95, bbox=BoundingBox(x=10, y=10, width=50, height=20), page=1),
        OCRWord(text="word2", confidence=0.93, bbox=BoundingBox(x=70, y=10, width=50, height=20), page=1),
        OCRWord(text="word3", confidence=0.90, bbox=BoundingBox(x=10, y=100, width=50, height=20), page=1),
    ]
    paragraphs = ocr_engine._group_into_paragraphs(words)
    # word1 and word2 are on same line → 1 paragraph
    # word3 is far below → separate paragraph
    assert len(paragraphs) == 2


def test_parse_empty_ocr_results(ocr_engine):
    """Empty OCR results should return empty page result."""
    result = ocr_engine._parse_ocr_results([], 1)
    assert result.text == ""
    assert result.word_count == 0
    assert result.confidence == 0.0


def test_downscale_large_image(ocr_engine):
    """Images larger than max dimension should be downscaled."""
    import numpy as np
    # Create oversized image
    big_image = np.zeros((4000, 4000, 3), dtype=np.uint8)
    result = ocr_engine._downscale_if_needed(big_image)
    assert result.shape[0] <= 3000
    assert result.shape[1] <= 3000


def test_ocr_result_schema():
    """OCRResult should properly compute confidence_percent."""
    from app.schemas.ocr import OCRResult, OCRPageResult
    result = OCRResult(
        pages=[],
        full_text="test",
        total_words=1,
        avg_confidence=0.968,
        processing_time_ms=100.0,
        needs_review=False,
        page_count=1,
    )
    assert result.confidence_percent == 96.8
