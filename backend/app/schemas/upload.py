"""
Pydantic Schemas — Upload Module
"""

from enum import Enum
from pydantic import BaseModel, Field


class DocumentType(str, Enum):
    PDF = "pdf"
    IMAGE = "image"
    TXT = "txt"
    DOCX = "docx"


class UploadResponse(BaseModel):
    status: str = "success"
    job_id: str = Field(..., description="UUID for this upload — use in subsequent API calls")
    filename: str
    file_size_kb: float
    document_type: DocumentType
    mime_type: str
    message: str = "File uploaded successfully. Use job_id in /translate or /ocr endpoints."
