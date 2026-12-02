"""
Document Analyzer Module — SentinelTranslate AI
=================================================
Model 1: Inspects uploaded documents to determine:
- document_type: Searchable PDF | Scanned PDF | Image | Text | DOCX
- page_count: Total pages
- contains_images: True/False
- contains_text: True/False
- should_ocr: Decision whether OCR is required or can be skipped
"""

from pathlib import Path
from typing import Dict, Any
import fitz  # PyMuPDF
from loguru import logger


class DocumentAnalyzer:
    """Production document analyzer engine for routing documents in the AI pipeline."""

    @staticmethod
    def analyze_document(file_path: Path) -> Dict[str, Any]:
        """
        Analyze document structure and text content.
        Returns document metadata dict.
        """
        ext = file_path.suffix.lower()

        if ext == ".pdf":
            return DocumentAnalyzer._analyze_pdf(file_path)
        elif ext in [".png", ".jpg", ".jpeg", ".bmp", ".webp"]:
            return {
                "document_type": "Image",
                "page_count": 1,
                "contains_images": True,
                "contains_text": False,
                "should_ocr": True,
                "extracted_text": "",
            }
        elif ext == ".txt":
            try:
                content = file_path.read_text(encoding="utf-8", errors="ignore")
                return {
                    "document_type": "Text",
                    "page_count": 1,
                    "contains_images": False,
                    "contains_text": True,
                    "should_ocr": False,
                    "extracted_text": content,
                }
            except Exception as e:
                logger.error(f"Error reading TXT file {file_path}: {e}")
                return {
                    "document_type": "Text",
                    "page_count": 1,
                    "contains_images": False,
                    "contains_text": False,
                    "should_ocr": False,
                    "extracted_text": "",
                }
        elif ext == ".docx":
            return DocumentAnalyzer._analyze_docx(file_path)
        else:
            # Fallback
            return {
                "document_type": "Unknown",
                "page_count": 1,
                "contains_images": False,
                "contains_text": False,
                "should_ocr": True,
                "extracted_text": "",
            }

    @staticmethod
    def _analyze_pdf(pdf_path: Path) -> Dict[str, Any]:
        """Analyze PDF document to distinguish between Searchable PDF vs Scanned PDF."""
        try:
            doc = fitz.open(str(pdf_path))
            page_count = len(doc)
            total_text_length = 0
            has_images = False

            extracted_pages = []

            for page in doc:
                text = page.get_text("text").strip()
                total_text_length += len(text)
                if text:
                    extracted_pages.append(text)
                if page.get_images():
                    has_images = True

            doc.close()

            # Rule: If average characters per page > 50, it is a Searchable PDF
            avg_chars_per_page = total_text_length / max(page_count, 1)

            if avg_chars_per_page > 50:
                doc_type = "Searchable PDF"
                should_ocr = False
                extracted_text = "\n\n--- Page Break ---\n\n".join(extracted_pages)
            else:
                doc_type = "Scanned PDF"
                should_ocr = True
                extracted_text = ""

            return {
                "document_type": doc_type,
                "page_count": page_count,
                "contains_images": has_images or (doc_type == "Scanned PDF"),
                "contains_text": not should_ocr,
                "should_ocr": should_ocr,
                "extracted_text": extracted_text,
            }

        except Exception as e:
            logger.error(f"Error analyzing PDF {pdf_path}: {e}")
            return {
                "document_type": "Scanned PDF",
                "page_count": 1,
                "contains_images": True,
                "contains_text": False,
                "should_ocr": True,
                "extracted_text": "",
            }

    @staticmethod
    def _analyze_docx(docx_path: Path) -> Dict[str, Any]:
        """Analyze DOCX document."""
        try:
            import docx  # python-docx
            doc = docx.Document(str(docx_path))
            paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
            full_text = "\n\n".join(paragraphs)

            return {
                "document_type": "DOCX",
                "page_count": max(1, len(paragraphs) // 30 + 1),
                "contains_images": False,
                "contains_text": bool(full_text),
                "should_ocr": False,
                "extracted_text": full_text,
            }
        except Exception as e:
            logger.warning(f"python-docx error analyzing {docx_path}: {e}")
            return {
                "document_type": "DOCX",
                "page_count": 1,
                "contains_images": False,
                "contains_text": False,
                "should_ocr": False,
                "extracted_text": "",
            }
