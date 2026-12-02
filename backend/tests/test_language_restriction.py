"""
Test Suite — Primary Objective & Language Restriction
======================================================
Verifies that ONLY Nepali and Sinhala documents are translated.
If any other language is uploaded/detected, the system returns:
"This prototype currently supports only Nepali and Sinhala documents."
"""

import pytest
from pathlib import Path
from app.services.document_service import DocumentService
from app.schemas.upload import DocumentType


@pytest.mark.asyncio
async def test_unsupported_language_rejection(tmp_path):
    """Test English document upload rejection with friendly message."""
    english_file = tmp_path / "english_doc.txt"
    english_file.write_text("This is an official document written in English language for testing.", encoding="utf-8")

    result = await DocumentService.process_document(
        file_path=english_file,
        document_type=DocumentType.TXT,
        job_id="test-job-eng",
    )

    assert result.status == "unsupported_language"
    assert result.message == "This prototype currently supports only Nepali and Sinhala documents."
    assert result.translated_text == "This prototype currently supports only Nepali and Sinhala documents."


@pytest.mark.asyncio
async def test_nepali_language_accepted(tmp_path):
    """Test Nepali document processing."""
    nepali_file = tmp_path / "nepali_doc.txt"
    nepali_file.write_text("नेपाली सेना र रक्षा मन्त्रालयले दशैं पर्वको शुभकामना व्यक्त गरे।", encoding="utf-8")

    result = await DocumentService.process_document(
        file_path=nepali_file,
        document_type=DocumentType.TXT,
        job_id="test-job-nep",
    )

    assert result.status == "success"
    assert result.source_language_code in ("npi_Deva", "ne")
    assert result.message is None or result.message == ""


@pytest.mark.asyncio
async def test_sinhala_language_accepted(tmp_path):
    """Test Sinhala document processing."""
    sinhala_file = tmp_path / "sinhala_doc.txt"
    sinhala_file.write_text("ශ්‍රී ලංකා යුද හමුදාව ජාතික ආරක්ෂාව සහ මුරකාවල මෙහෙයුම ක්‍රියාත්මක කරයි.", encoding="utf-8")

    result = await DocumentService.process_document(
        file_path=sinhala_file,
        document_type=DocumentType.TXT,
        job_id="test-job-sin",
    )

    assert result.status == "success"
    assert result.source_language_code in ("sin_Sinh", "si")
