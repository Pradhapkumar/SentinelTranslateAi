"""
Pydantic Schemas — Export Module
"""

from enum import Enum
from pydantic import BaseModel, Field


class ExportFormat(str, Enum):
    TXT = "txt"
    JSON = "json"
    DOCX = "docx"
    PDF = "pdf"


class ExportRequest(BaseModel):
    job_id: str
    format: ExportFormat
    include_ocr: bool = True
    include_ner: bool = True
    include_cultural_notes: bool = True
    include_metadata: bool = True
