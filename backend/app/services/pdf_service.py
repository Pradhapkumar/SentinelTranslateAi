"""
PDF Service — SentinelTranslate AI
=====================================
Intelligent PDF routing:
  - Searchable PDF → direct text extraction via PyMuPDF (never OCR)
  - Scanned PDF → page-level OCR via PaddleOCR

Never performs OCR on a searchable PDF.
"""

import asyncio
from pathlib import Path
from typing import Optional

import fitz  # PyMuPDF
from loguru import logger

from app.core.config import settings
from app.ocr.paddle_ocr import OCREngine
from app.schemas.ocr import OCRResult, OCRPageResult


# Minimum character count to consider a page "searchable"
SEARCHABLE_MIN_CHARS_PER_PAGE = 30


class PDFService:
    """Handles intelligent PDF routing and text extraction."""

    @staticmethod
    def detect_pdf_type(pdf_path: Path) -> tuple[str, list[int]]:
        """
        Analyze PDF to determine if it's searchable or scanned.

        Returns:
            (pdf_type, scanned_page_indices)
            pdf_type: 'searchable' | 'scanned' | 'mixed'
            scanned_page_indices: list of 0-indexed pages that need OCR
        """
        doc = fitz.open(str(pdf_path))
        total_pages = min(len(doc), settings.OCR_MAX_PAGES)

        searchable_pages: list[int] = []
        scanned_pages: list[int] = []

        for i in range(total_pages):
            page = doc[i]
            text = page.get_text("text").strip()
            char_count = len(text.replace(" ", "").replace("\n", ""))

            if char_count >= SEARCHABLE_MIN_CHARS_PER_PAGE:
                searchable_pages.append(i)
            else:
                scanned_pages.append(i)

        doc.close()

        if not scanned_pages:
            pdf_type = "searchable"
        elif not searchable_pages:
            pdf_type = "scanned"
        else:
            pdf_type = "mixed"

        logger.info(
            f"PDF '{pdf_path.name}': type={pdf_type}, "
            f"searchable={len(searchable_pages)}, scanned={len(scanned_pages)}"
        )
        return pdf_type, scanned_pages

    @staticmethod
    def extract_searchable_text(pdf_path: Path) -> str:
        """
        Extract text directly from searchable PDF using PyMuPDF.
        Preserves paragraph structure.
        """
        doc = fitz.open(str(pdf_path))
        pages_text: list[str] = []
        max_pages = min(len(doc), settings.OCR_MAX_PAGES)

        for i in range(max_pages):
            page = doc[i]
            blocks = page.get_text("blocks")  # Returns list of (x0,y0,x1,y1,text,...)

            # Sort blocks by vertical position (top to bottom)
            sorted_blocks = sorted(blocks, key=lambda b: b[1])

            page_paragraphs = [b[4].strip() for b in sorted_blocks if b[4].strip()]
            pages_text.append("\n\n".join(page_paragraphs))

        doc.close()
        full_text = "\n\n--- Page Break ---\n\n".join(t for t in pages_text if t)
        logger.debug(f"Extracted {len(full_text)} chars from searchable PDF")
        return full_text

    @staticmethod
    def get_page_count(pdf_path: Path) -> int:
        """Get exact page count of PDF."""
        try:
            doc = fitz.open(str(pdf_path))
            count = len(doc)
            doc.close()
            return count
        except Exception:
            return 1

    @staticmethod
    async def process_pdf(pdf_path: Path) -> tuple[str, "OCRResult | None", bool, int]:
        """
        Full PDF processing pipeline.

        Returns:
            (extracted_text, ocr_result_or_none, ocr_was_used, page_count)
        """
        page_count = PDFService.get_page_count(pdf_path)
        pdf_type, scanned_pages = PDFService.detect_pdf_type(pdf_path)

        if pdf_type == "searchable":
            # Direct extraction — no OCR
            text = PDFService.extract_searchable_text(pdf_path)
            return text, None, False, page_count

        elif pdf_type == "scanned":
            # Full OCR
            ocr_engine = OCREngine.get_instance()
            ocr_result = await ocr_engine.ocr_pdf_pages(pdf_path, scanned_pages)
            return ocr_result.full_text, ocr_result, True, page_count

        else:  # mixed
            # Extract searchable pages + OCR scanned pages
            searchable_text = ""
            ocr_result = None

            # Get text from searchable pages
            doc = fitz.open(str(pdf_path))
            total = min(len(doc), settings.OCR_MAX_PAGES)
            searchable_indices = [i for i in range(total) if i not in scanned_pages]

            page_texts: list[tuple[int, str]] = []

            for idx in searchable_indices:
                page = doc[idx]
                text = page.get_text("text").strip()
                page_texts.append((idx, text))

            doc.close()

            # OCR scanned pages
            if scanned_pages:
                ocr_engine = OCREngine.get_instance()
                ocr_result = await ocr_engine.ocr_pdf_pages(pdf_path, scanned_pages)
                for i, page_result in enumerate(ocr_result.pages):
                    page_texts.append((scanned_pages[i], page_result.text))

            # Reconstruct in page order
            page_texts.sort(key=lambda x: x[0])
            full_text = "\n\n--- Page Break ---\n\n".join(t for _, t in page_texts if t)

            return full_text, ocr_result, bool(scanned_pages), page_count

