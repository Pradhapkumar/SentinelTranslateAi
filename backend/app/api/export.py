"""
Export API — /api/v1/export/{format}
======================================
Export translation results in multiple formats: PDF, DOCX, JSON, TXT.

The request body contains all the translation data (from /translate response).
This allows the frontend to send back the full result for export generation.
"""

from fastapi import APIRouter
from fastapi.responses import Response
from pydantic import BaseModel, Field
from typing import Optional, Any

from app.services.export_service import ExportService

router = APIRouter()


class ExportData(BaseModel):
    """Translation result data sent from frontend for export."""
    source_language: str = ""
    translation_model: str = ""
    trust_score: float = 0.0
    ocr_used: bool = False
    ocr_text: str = ""
    translated_text: str = ""
    ocr_confidence: Optional[float] = None
    language_confidence: float = 0.0
    translation_quality: float = 0.0
    trust_label: Optional[str] = None
    cultural_notes: list[dict] = Field(default_factory=list)
    entities: list[dict] = Field(default_factory=list)
    ocr_time_ms: Optional[float] = None
    lang_detect_time_ms: Optional[float] = None
    translation_time_ms: Optional[float] = None
    total_time_ms: Optional[float] = None


@router.post(
    "/export/pdf",
    summary="Export translation result as PDF",
    response_class=Response,
)
async def export_pdf(data: ExportData) -> Response:
    """Generate and download a formatted PDF report."""
    content = ExportService.export_pdf(data.model_dump())
    return Response(
        content=content,
        media_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=sentinel_translation.pdf"
        },
    )


@router.post(
    "/export/docx",
    summary="Export translation result as DOCX",
    response_class=Response,
)
async def export_docx(data: ExportData) -> Response:
    """Generate and download a formatted Word document."""
    content = ExportService.export_docx(data.model_dump())
    return Response(
        content=content,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        headers={
            "Content-Disposition": "attachment; filename=sentinel_translation.docx"
        },
    )


@router.post(
    "/export/json",
    summary="Export translation result as structured JSON",
    response_class=Response,
)
async def export_json(data: ExportData) -> Response:
    """Generate and download a structured JSON export."""
    content = ExportService.export_json(data.model_dump())
    return Response(
        content=content,
        media_type="application/json",
        headers={
            "Content-Disposition": "attachment; filename=sentinel_translation.json"
        },
    )


@router.post(
    "/export/txt",
    summary="Export translation result as plain text",
    response_class=Response,
)
async def export_txt(data: ExportData) -> Response:
    """Generate and download a plain text export."""
    content = ExportService.export_txt(data.model_dump())
    return Response(
        content=content,
        media_type="text/plain; charset=utf-8",
        headers={
            "Content-Disposition": "attachment; filename=sentinel_translation.txt"
        },
    )


@router.post(
    "/export/csv",
    summary="Export translation result as CSV",
    response_class=Response,
)
async def export_csv(data: ExportData) -> Response:
    """Generate and download a CSV report."""
    content = ExportService.export_csv(data.model_dump())
    return Response(
        content=content,
        media_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition": "attachment; filename=sentinel_translation.csv"
        },
    )
