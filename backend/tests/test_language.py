"""
Language Detection Tests — SentinelTranslate AI
"""

import pytest
from app.language.detector import LanguageDetector
from app.schemas.language import ScriptType


@pytest.fixture
def detector():
    return LanguageDetector.get_instance()


def test_detect_devanagari_unicode(detector):
    """Test Unicode-based detection for Devanagari script text."""
    text = "नेपाल सरकारको सूचना"  # Nepal government notice
    result = detector.detect(text)
    assert result.flores_code in ["npi_Deva", "hin_Deva"]
    assert result.script == ScriptType.DEVANAGARI
    assert result.confidence > 0.5


def test_detect_sinhala_unicode(detector):
    """Test Unicode-based detection for Sinhala script text."""
    text = "ශ්‍රී ලංකා රජය"  # Government of Sri Lanka
    result = detector.detect(text)
    assert result.flores_code == "sin_Sinh"
    assert result.script == ScriptType.SINHALA


def test_detect_empty_text(detector):
    """Empty text should return unknown."""
    result = detector.detect("")
    assert result.flores_code == "unknown"
    assert result.confidence == 0.0


def test_detect_english_text(detector):
    """English text should not be reported as supported."""
    result = detector.detect("Hello, this is an English sentence.")
    assert not result.is_supported or result.flores_code == "eng_Latn"


def test_processing_time_recorded(detector):
    """Processing time should always be set."""
    result = detector.detect("नमस्कार")
    assert result.processing_time_ms >= 0.0


def test_script_detection_devanagari(detector):
    """Script detection should identify Devanagari."""
    script = LanguageDetector.detect_script("धन्यवाद")
    assert script == ScriptType.DEVANAGARI


def test_script_detection_sinhala(detector):
    """Script detection should identify Sinhala."""
    script = LanguageDetector.detect_script("ආයුබෝවන්")
    assert script == ScriptType.SINHALA


def test_script_detection_latin(detector):
    script = LanguageDetector.detect_script("Hello World")
    assert script == ScriptType.LATIN
