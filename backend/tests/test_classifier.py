"""
Unit tests for DocumentAnalyzer & DocumentClassifier — SentinelTranslate AI
"""

from pathlib import Path
from app.services.document_analyzer import DocumentAnalyzer
from app.services.document_classifier import DocumentClassifier


def test_document_classifier_passport():
    text = "REPUBLIC OF NEPAL PASSPORT Surname: Sharma Given Name: Ram Date of Birth: 15/04/1990"
    res = DocumentClassifier.classify(text)
    assert res["category"] == "Passport"
    assert res["confidence"] > 0.60


def test_document_classifier_government():
    text = "नेपाल सरकार गृह मन्त्रालय राजपत्र सूचना Circular department notice"
    res = DocumentClassifier.classify(text)
    assert res["category"] == "Government Notice"


def test_document_analyzer_txt(tmp_path):
    txt_file = tmp_path / "sample.txt"
    txt_file.write_text("Hello text document", encoding="utf-8")

    res = DocumentAnalyzer.analyze_document(txt_file)
    assert res["document_type"] == "Text"
    assert res["page_count"] == 1
    assert res["should_ocr"] is False
    assert res["extracted_text"] == "Hello text document"
