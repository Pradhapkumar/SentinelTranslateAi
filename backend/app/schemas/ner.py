"""
Pydantic Schemas — NER Module
"""

from enum import Enum
from pydantic import BaseModel, Field


class EntityType(str, Enum):
    PERSON = "PERSON"
    ORG = "ORG"
    GPE = "GPE"
    LOCATION = "LOCATION"
    DATE = "DATE"
    TIME = "TIME"
    PHONE = "PHONE"
    EMAIL = "EMAIL"
    PASSPORT = "PASSPORT"
    GOVT_ID = "GOVT_ID"
    MILITARY_UNIT = "MILITARY_UNIT"
    OTHER = "OTHER"



class NEREntity(BaseModel):
    id: int
    text: str
    entity_type: EntityType
    label: str = Field(..., description="Human-readable label")
    start: int = Field(..., description="Character start offset in translated text")
    end: int = Field(..., description="Character end offset")
    confidence: float = Field(..., ge=0.0, le=1.0)
    source: str = Field(..., description="spacy | regex")


class NERResult(BaseModel):
    entities: list[NEREntity]
    entity_count: int
    text_length: int


class NERRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=50000, description="English text for NER")


class NERResponse(BaseModel):
    status: str = "success"
    result: NERResult
