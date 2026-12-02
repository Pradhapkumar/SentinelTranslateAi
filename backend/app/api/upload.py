"""
Upload API — /api/v1/upload
============================
Accepts file uploads, validates them, saves to temp storage.
Returns a job_id for use in subsequent pipeline calls.
"""

from fastapi import APIRouter, UploadFile, File, BackgroundTasks
from loguru import logger

from app.schemas.upload import UploadResponse
from app.utils.file_utils import (
    validate_upload,
    detect_document_type,
    generate_job_id,
    save_upload_to_temp,
)
from app.security.file_security import FileSecurityManager

router = APIRouter()


@router.post("/upload", response_model=UploadResponse, summary="Upload a document for processing")
async def upload_file(
    file: UploadFile = File(..., description="Document to process (PDF, PNG, JPG, TXT, DOCX)"),
) -> UploadResponse:
    """
    Upload a document to the processing pipeline.

    Validates:
    - File extension (PDF, PNG, JPG, JPEG, TXT, DOCX)
    - MIME type
    - File size (max 50MB)

    Returns a `job_id` to use in `/translate`, `/ocr`, and `/export` endpoints.
    """
    content = await file.read()
    filename = file.filename or "upload.bin"

    # Validate
    validate_upload(file, content)

    # Generate job ID and save
    job_id = generate_job_id()
    temp_path = save_upload_to_temp(content, job_id, filename)

    doc_type = detect_document_type(filename)
    size_kb = round(len(content) / 1024, 2)

    logger.info(
        f"Upload: job={job_id} file={filename} "
        f"type={doc_type} size={size_kb}KB"
    )

    return UploadResponse(
        job_id=job_id,
        filename=filename,
        file_size_kb=size_kb,
        document_type=doc_type,
        mime_type=file.content_type or "application/octet-stream",
    )
