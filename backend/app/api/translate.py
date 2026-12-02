"""
Translate API — /api/v1/translate
===================================
Full pipeline endpoint: OCR → Language Detection → Translation
→ NER → Cultural Context → Quality Scoring

Accepts job_id from /upload OR inline text with source_lang.
"""

from pathlib import Path
from typing import Optional

from fastapi import APIRouter, BackgroundTasks, Query
from pydantic import BaseModel, Field
from loguru import logger

from app.core.config import settings
from app.core.exceptions import SentinelError
from app.schemas.translate import FullPipelineResponse, TranslateRequest
from app.services.document_service import DocumentService
from app.utils.file_utils import detect_document_type, generate_job_id, save_upload_to_temp
from app.security.file_security import FileSecurityManager

router = APIRouter()


class TranslateJobRequest(BaseModel):
    job_id: str = Field(..., description="Job ID from /upload endpoint")
    domain: Optional[str] = Field(
        default=None,
        description="Optional domain: government | legal | defense | military | tourism | culture | education"
    )


class TranslateTextRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=50000, description="Raw text to translate")
    source_lang: str = Field(
        default="auto",
        description="FLORES-200 code (npi_Deva | sin_Sinh) or 'auto' for auto-detection"
    )
    domain: Optional[str] = None


@router.post(
    "/translate",
    response_model=FullPipelineResponse,
    summary="Run full translation pipeline on an uploaded document",
)
async def translate_document(
    request: TranslateJobRequest,
    background_tasks: BackgroundTasks,
) -> FullPipelineResponse:
    """
    Run the complete pipeline on a previously uploaded document:
    1. OCR (for images/scanned PDFs)
    2. Language detection
    3. Translation memory lookup
    4. Vocabulary injection
    5. Neural translation (IndicTrans2 → NLLB fallback)
    6. Cultural context extraction
    7. Named entity recognition
    8. Quality scoring
    9. Audit logging

    Returns a fully populated result with all pipeline outputs.
    """
    job_id = request.job_id
    temp_dir = settings.TEMP_DIR

    # Find the temp file for this job
    temp_file = _find_temp_file(job_id, temp_dir)
    if temp_file is None:
        raise ValueError(
            f"No uploaded file found for job_id '{job_id}'. "
            "Please upload a file first via /upload."
        )

    doc_type = detect_document_type(temp_file.name)

    logger.info(f"Translate pipeline start: job={job_id} type={doc_type}")

    result = await DocumentService.process_document(
        file_path=temp_file,
        document_type=doc_type,
        job_id=job_id,
        domain=request.domain,
    )

    # Schedule secure temp file deletion
    if settings.AUTO_DELETE_TEMP:
        background_tasks.add_task(FileSecurityManager.secure_delete, temp_file)

    return result


@router.post(
    "/translate/text",
    response_model=FullPipelineResponse,
    summary="Translate raw text (no file upload needed)",
)
async def translate_text(
    request: TranslateTextRequest,
) -> FullPipelineResponse:
    """
    Translate raw text directly — no file upload needed.
    Text is saved temporarily then processed through the full pipeline.
    """
    job_id = generate_job_id()

    # Save text as temp TXT file
    temp_path = save_upload_to_temp(
        request.text.encode("utf-8"),
        job_id,
        "input.txt"
    )

    from app.schemas.upload import DocumentType
    result = await DocumentService.process_document(
        file_path=temp_path,
        document_type=DocumentType.TXT,
        job_id=job_id,
        domain=request.domain,
    )

    # Cleanup
    FileSecurityManager.secure_delete(temp_path)

    return result


def _find_temp_file(job_id: str, temp_dir: Path) -> Optional[Path]:
    """Find the temp file for a given job_id (any extension)."""
    if not temp_dir.exists():
        return None
    for f in temp_dir.iterdir():
        if f.stem == job_id:
            return f
    return None
