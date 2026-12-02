"""
OCR API — /api/v1/ocr
=======================
OCR-only endpoint — returns editable sandbox JSON for frontend correction.
"""

from pathlib import Path
from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field
from loguru import logger

from app.core.config import settings
from app.ocr.paddle_ocr import OCREngine
from app.schemas.ocr import OCRSandboxResponse
from app.utils.file_utils import detect_document_type
from app.schemas.upload import DocumentType
from app.services.pdf_service import PDFService

router = APIRouter()


class OCRJobRequest(BaseModel):
    job_id: str = Field(..., description="Job ID from /upload endpoint")


@router.post(
    "/ocr",
    response_model=OCRSandboxResponse,
    summary="Run OCR only — returns editable result for sandbox",
)
async def run_ocr(request: OCRJobRequest) -> OCRSandboxResponse:
    """
    Run OCR on an uploaded document and return structured, editable results.

    The response includes:
    - Full extracted text
    - Per-word bounding boxes and confidence scores
    - Paragraph groupings
    - A `needs_review` flag if confidence < 90%
    - `editable: true` — intended for frontend OCR sandbox

    Use the returned text in /translate/text if you need to correct OCR errors
    before running translation.
    """
    job_id = request.job_id
    temp_dir = settings.TEMP_DIR

    # Find temp file
    temp_file = _find_temp_file(job_id, temp_dir)
    if temp_file is None:
        raise ValueError(f"No file found for job_id '{job_id}'")

    doc_type = detect_document_type(temp_file.name)
    ocr_engine = OCREngine.get_instance()

    if doc_type == DocumentType.IMAGE:
        result = await ocr_engine.ocr_image(temp_file)
    elif doc_type == DocumentType.PDF:
        _, scanned = PDFService.detect_pdf_type(temp_file)
        if not scanned:
            # Searchable PDF — extract directly
            text = PDFService.extract_searchable_text(temp_file)
            from app.schemas.ocr import OCRResult, OCRPageResult
            result = OCRResult(
                pages=[OCRPageResult(
                    page_number=1,
                    text=text,
                    words=[],
                    paragraphs=[],
                    confidence=1.0,
                    word_count=len(text.split()),
                )],
                full_text=text,
                total_words=len(text.split()),
                avg_confidence=1.0,
                processing_time_ms=0.0,
                needs_review=False,
                page_count=1,
            )
        else:
            result = await ocr_engine.ocr_pdf_pages(temp_file, scanned)
    else:
        # TXT / DOCX — read directly
        if doc_type == DocumentType.TXT:
            text = temp_file.read_text(encoding="utf-8", errors="replace")
        else:
            from app.services.document_service import DocumentService
            text = DocumentService._extract_docx(temp_file)

        from app.schemas.ocr import OCRResult, OCRPageResult
        result = OCRResult(
            pages=[OCRPageResult(
                page_number=1,
                text=text,
                words=[],
                paragraphs=[],
                confidence=1.0,
                word_count=len(text.split()),
            )],
            full_text=text,
            total_words=len(text.split()),
            avg_confidence=1.0,
            processing_time_ms=0.0,
            needs_review=False,
            page_count=1,
        )

    logger.info(
        f"OCR complete: job={job_id} conf={result.avg_confidence:.2%} "
        f"words={result.total_words} needs_review={result.needs_review}"
    )

    return OCRSandboxResponse(
        job_id=job_id,
        pages=result.pages,
        full_text=result.full_text,
        avg_confidence=result.avg_confidence,
        needs_review=result.needs_review,
        editable=True,
        processing_time_ms=result.processing_time_ms,
    )


def _find_temp_file(job_id: str, temp_dir: Path) -> Optional[Path]:
    if not temp_dir.exists():
        return None
    for f in temp_dir.iterdir():
        if f.stem == job_id:
            return f
    return None
