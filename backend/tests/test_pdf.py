"""
PDF Service Tests — SentinelTranslate AI
"""

import pytest
from pathlib import Path
import tempfile
import io


def _create_searchable_pdf() -> Path:
    """Create a minimal searchable PDF for testing."""
    try:
        import fitz
        doc = fitz.open()
        page = doc.new_page()
        page.insert_text((50, 50), "Hello from a searchable PDF. " * 10)
        buf = io.BytesIO()
        doc.save(buf)
        buf.seek(0)

        tmp = tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)
        tmp.write(buf.read())
        tmp.close()
        return Path(tmp.name)
    except ImportError:
        pytest.skip("PyMuPDF not installed")


def test_pdf_type_detection_searchable():
    """Searchable PDF should be detected as 'searchable'."""
    from app.services.pdf_service import PDFService
    pdf_path = _create_searchable_pdf()
    try:
        pdf_type, scanned_pages = PDFService.detect_pdf_type(pdf_path)
        assert pdf_type == "searchable"
        assert len(scanned_pages) == 0
    finally:
        pdf_path.unlink(missing_ok=True)


def test_searchable_text_extraction():
    """Text extraction from searchable PDF should work."""
    from app.services.pdf_service import PDFService
    pdf_path = _create_searchable_pdf()
    try:
        text = PDFService.extract_searchable_text(pdf_path)
        assert len(text) > 10
        assert "searchable" in text.lower() or len(text) > 0
    finally:
        pdf_path.unlink(missing_ok=True)
