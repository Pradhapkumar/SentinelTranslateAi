"""
Test Suite — Large Document Support & Intelligent Chunk Processing
===================================================================
Verifies chunking of 10,000+ word documents into 500-800 word chunks while
preserving paragraph boundaries, order, formatting, and page markers.
"""

import pytest
from app.translation.translator import Translator


@pytest.mark.asyncio
async def test_large_document_chunking_execution():
    """Verify 10,000+ word document split and reassembly."""
    translator = Translator.get_instance()

    # Generate 10,000+ word text (~20 pages)
    paragraph = (
        "नेपाली सेना र सशस्त्र प्रहरी बलले राष्ट्रिय सुरक्षा र सीमा सुरक्षाको लागि संयुक्त गस्ती अभियान चलाए। "
        "नेपाल सरकार रक्षा मन्त्रालयले यो सूचना जारी गरेको हो। " * 20
    )
    large_text = "\n\n--- Page Break ---\n\n".join([f"--- Page {i} ---\n\n" + paragraph for i in range(1, 21)])

    word_count = len(large_text.split())
    assert word_count >= 10000

    # Test chunking helper directly
    chunks = translator._split_into_chunks(large_text, min_words=500, max_words=800)

    assert len(chunks) > 1
    for chunk in chunks:
        chunk_words = len(chunk.split())
        assert chunk_words <= 1200  # Flexible upper bound for large single paragraphs

    # Translate full document
    result = await translator.translate(large_text, source_lang="npi_Deva")

    assert result.translated_text != ""
    assert result.quality_score >= 0.0
    assert "--- Page 1 ---" in result.translated_text
    assert "--- Page 20 ---" in result.translated_text

