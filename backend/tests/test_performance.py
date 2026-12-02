"""
Performance Tests — SentinelTranslate AI
"""

import time
import pytest
from app.language.detector import LanguageDetector
from app.services.quality_service import QualityService
from app.knowledge.vocabulary import VocabularyManager


def test_language_detection_speed():
    """Language detection should complete in < 500ms."""
    detector = LanguageDetector.get_instance()
    text = "नेपाल सरकारको सूचना — दशैंको अवसरमा बिदा।" * 5

    start = time.perf_counter()
    result = detector.detect(text)
    elapsed_ms = (time.perf_counter() - start) * 1000

    assert elapsed_ms < 500, f"Language detection too slow: {elapsed_ms:.1f}ms"


def test_vocabulary_injection_speed():
    """Vocabulary injection should be fast even with large text."""
    vm = VocabularyManager.get_instance()
    text = "सरकार मन्त्रालय विभाग कार्यालय सचिव " * 100  # Large text

    start = time.perf_counter()
    modified, terms = vm.apply_vocabulary(text, "npi_Deva")
    elapsed_ms = (time.perf_counter() - start) * 1000

    assert elapsed_ms < 200, f"Vocabulary injection too slow: {elapsed_ms:.1f}ms"


def test_trust_score_computation_speed():
    """Trust score computation should be nearly instant."""
    start = time.perf_counter()
    for _ in range(1000):
        QualityService.compute_trust_score(0.95, 0.90, 0.88)
    elapsed_ms = (time.perf_counter() - start) * 1000

    assert elapsed_ms < 50, f"Trust score computation too slow: {elapsed_ms:.1f}ms for 1000 calls"


def test_export_txt_speed():
    """TXT export should complete in < 100ms even for large text."""
    from app.services.export_service import ExportService

    data = {
        "source_language": "Nepali",
        "translation_model": "IndicTrans2",
        "trust_score": 0.92,
        "ocr_text": "नमस्कार " * 500,
        "translated_text": "Hello " * 500,
        "cultural_notes": [],
        "entities": [],
    }

    start = time.perf_counter()
    result = ExportService.export_txt(data)
    elapsed_ms = (time.perf_counter() - start) * 1000

    assert elapsed_ms < 100, f"TXT export too slow: {elapsed_ms:.1f}ms"
    assert len(result) > 0
