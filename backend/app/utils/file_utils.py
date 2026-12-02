"""
File Utilities — SentinelTranslate AI
=======================================
File validation (size, extension, MIME type) and type detection.
"""

import mimetypes
import uuid
from pathlib import Path

from fastapi import UploadFile

from app.core.config import settings
from app.core.exceptions import (
    UnsupportedFileTypeError,
    FileTooLargeError,
)
from app.schemas.upload import DocumentType


def validate_upload(file: UploadFile, content: bytes) -> None:
    """
    Validate uploaded file against size, extension, and MIME type constraints.
    Raises appropriate exceptions on failure.
    """
    # Check extension
    filename = file.filename or "unknown"
    ext = Path(filename).suffix.lower()
    if ext not in settings.ALLOWED_EXTENSIONS:
        raise UnsupportedFileTypeError(ext)

    # Check MIME type
    content_type = file.content_type or ""
    if content_type and content_type not in settings.ALLOWED_MIME_TYPES:
        # Some clients send wrong MIME — do extension-based fallback
        guessed, _ = mimetypes.guess_type(filename)
        if guessed not in settings.ALLOWED_MIME_TYPES:
            raise UnsupportedFileTypeError(content_type)

    # Check size
    size_mb = len(content) / (1024 * 1024)
    if size_mb > settings.MAX_FILE_SIZE_MB:
        raise FileTooLargeError(size_mb, settings.MAX_FILE_SIZE_MB)


def detect_document_type(filename: str) -> DocumentType:
    """Map file extension to DocumentType enum."""
    ext = Path(filename).suffix.lower()
    mapping = {
        ".pdf": DocumentType.PDF,
        ".png": DocumentType.IMAGE,
        ".jpg": DocumentType.IMAGE,
        ".jpeg": DocumentType.IMAGE,
        ".txt": DocumentType.TXT,
        ".docx": DocumentType.DOCX,
    }
    return mapping.get(ext, DocumentType.TXT)


def generate_job_id() -> str:
    """Generate a unique job ID for tracking uploads through the pipeline."""
    return str(uuid.uuid4())


def save_upload_to_temp(content: bytes, job_id: str, original_filename: str) -> Path:
    """
    Save uploaded bytes to temp directory with job ID as filename.
    Returns the path to the saved file.
    """
    ext = Path(original_filename).suffix.lower()
    temp_path = settings.TEMP_DIR / f"{job_id}{ext}"
    settings.TEMP_DIR.mkdir(parents=True, exist_ok=True)
    temp_path.write_bytes(content)
    return temp_path
