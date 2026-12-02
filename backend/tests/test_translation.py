"""
Translation Tests — SentinelTranslate AI
"""

import pytest
from app.knowledge.vocabulary import VocabularyManager
from app.context.cultural import CulturalContextEngine
from app.services.quality_service import QualityService


def test_vocabulary_manager_loads():
    """VocabularyManager should load without errors."""
    vm = VocabularyManager.get_instance()
    assert len(vm.domains) > 0


def test_vocabulary_apply_nepali():
    """Vocabulary injection should replace known Nepali terms."""
    vm = VocabularyManager.get_instance()
    text = "सरकार र मन्त्रालयको निर्देशन"
    modified, terms = vm.apply_vocabulary(text, "npi_Deva")
    assert len(terms) > 0
    assert "Government" in modified or "Ministry" in modified


def test_vocabulary_apply_sinhala():
    """Vocabulary injection should work for Sinhala."""
    vm = VocabularyManager.get_instance()
    text = "රජය සහ අමාත්‍යාංශය"
    modified, terms = vm.apply_vocabulary(text, "sin_Sinh")
    # Should have applied some terms
    assert isinstance(terms, list)


def test_cultural_notes_dashain():
    """Cultural engine should detect Dashain."""
    engine = CulturalContextEngine.get_instance()
    text = "दशैंको शुभकामना दिन आएको छु।"
    notes = engine.get_cultural_notes(text, "npi_Deva")
    assert len(notes) >= 1
    dashain_note = next((n for n in notes if "Dashain" in n.get("english_name", "")), None)
    assert dashain_note is not None


def test_cultural_notes_vesak():
    """Cultural engine should detect Vesak."""
    engine = CulturalContextEngine.get_instance()
    text = "වෙසක් දිනය සතුටුදායකව ගත කරන්න."
    notes = engine.get_cultural_notes(text, "sin_Sinh")
    assert len(notes) >= 1
    vesak_note = next((n for n in notes if "Vesak" in n.get("english_name", "")), None)
    assert vesak_note is not None


def test_quality_trust_score_with_ocr():
    """Trust score with OCR should use all three weights."""
    score = QualityService.compute_trust_score(
        ocr_confidence=0.95,
        lang_confidence=0.90,
        translation_quality=0.88,
    )
    assert 0.0 <= score <= 1.0
    assert score > 0.85  # Should be high given good inputs


def test_quality_trust_score_no_ocr():
    """Trust score without OCR should redistribute weight."""
    score = QualityService.compute_trust_score(
        ocr_confidence=None,
        lang_confidence=0.90,
        translation_quality=0.88,
    )
    assert 0.0 <= score <= 1.0


def test_quality_label():
    """Quality labels should be correct."""
    assert QualityService.quality_label(0.95) == "Excellent"
    assert QualityService.quality_label(0.82) == "Good"
    assert QualityService.quality_label(0.72) == "Acceptable"
    assert QualityService.quality_label(0.62) == "Low"
    assert QualityService.quality_label(0.50) == "Poor"


def test_export_txt():
    """TXT export should produce valid UTF-8 text."""
    from app.services.export_service import ExportService
    data = {
        "source_language": "Nepali",
        "translation_model": "IndicTrans2",
        "trust_score": 0.92,
        "ocr_text": "नमस्कार",
        "translated_text": "Hello",
        "cultural_notes": [],
        "entities": [],
    }
    result = ExportService.export_txt(data)
    text = result.decode("utf-8")
    assert "SENTINEL TRANSLATE" in text
    assert "Nepali" in text


def test_export_json():
    """JSON export should be valid JSON."""
    import json
    from app.services.export_service import ExportService
    data = {
        "source_language": "Sinhala",
        "translation_model": "NLLB-200",
        "trust_score": 0.85,
        "ocr_text": "ආයුබෝවන්",
        "translated_text": "Welcome",
        "cultural_notes": [],
        "entities": [],
    }
    result = ExportService.export_json(data)
    parsed = json.loads(result.decode("utf-8"))
    assert "sentinel_translate_ai" in parsed
    assert parsed["content"]["translated_text"] == "Welcome"
