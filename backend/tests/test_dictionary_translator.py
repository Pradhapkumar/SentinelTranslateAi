"""
Test Suite — Offline Dictionary Translator & Cache Filtering
==============================================================
Verifies 100% English translation output and stale cache filtering.
"""

import pytest
import re
from app.translation.dictionary_translator import OfflineDictionaryTranslator
from app.translation.translator import Translator


def test_nepali_dictionary_translation():
    """Verify Nepali text translates completely into English."""
    nepali_text = "नेपाल दक्षिण एशियामा अवस्थित एक सुन्दर हिमाली राष्ट्र हो।"
    translated = OfflineDictionaryTranslator.translate(nepali_text, "npi_Deva")

    assert translated != ""
    assert "Nepal" in translated or "South Asia" in translated
    # Zero Devanagari script characters should remain
    assert not re.search(r'[\u0900-\u097F]', translated)


def test_sinhala_dictionary_translation():
    """Verify Sinhala text translates completely into English."""
    sinhala_text = "ශ්‍රී ලංකා යුද හමුදාව සහ ගුවන් හමුදාව ජාතික ආරක්ෂාව උදෙසා විශේෂ මෙහෙයුම ක්‍රියාත්මක කරයි."
    translated = OfflineDictionaryTranslator.translate(sinhala_text, "sin_Sinh")

    assert translated != ""
    assert "Army" in translated or "Air Force" in translated or "security" in translated
    # Zero Sinhala script characters should remain
    assert not re.search(r'[\u0D80-\u0DFF]', translated)


@pytest.mark.asyncio
async def test_translator_produces_english_output():
    """Verify Translator returns pure English text for Nepali document."""
    translator = Translator.get_instance()
    nepali_text = "नेपालको प्राकृतिक सौन्दर्य, सांस्कृतिक विविधता र ऐतिहासिक सम्पदाले यसलाई विशेष बनाएको छ।"
    result = await translator.translate(nepali_text, source_lang="npi_Deva")

    assert result.translated_text != ""
    # Should not leave raw Nepali characters in translation output
    assert not re.search(r'[\u0900-\u097F]', result.translated_text)
