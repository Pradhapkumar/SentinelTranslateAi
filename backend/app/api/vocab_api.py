"""
Custom Vocabulary Management API — SentinelTranslate AI
=========================================================
Feature 7: Admin endpoints to Add, Search, and Delete custom vocabulary terms.
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from app.services.custom_vocab_service import CustomVocabService

router = APIRouter()


class TermCreatePayload(BaseModel):
    source_language: str = Field(..., example="npi_Deva")
    native_term: str = Field(..., example="जङ्गी अड्डा")
    english_term: str = Field(..., example="Army Headquarters")
    domain: str = Field(default="custom", example="military")


@router.get("/vocabulary", summary="Get or search custom vocabulary terms")
async def get_vocabulary(
    query: Optional[str] = None,
    source_language: Optional[str] = None,
) -> Dict[str, Any]:
    """Search or list custom vocabulary entries stored in SQLite."""
    terms = await CustomVocabService.search_terms(query=query, source_language=source_language)
    return {"total": len(terms), "terms": terms}


@router.post("/vocabulary", summary="Add a new custom vocabulary term")
async def add_vocabulary(payload: TermCreatePayload) -> Dict[str, Any]:
    """Add a new custom domain term to local SQLite database."""
    try:
        term = await CustomVocabService.add_term(
            source_language=payload.source_language,
            native_term=payload.native_term,
            english_term=payload.english_term,
            domain=payload.domain,
        )
        return {"status": "success", "term": term}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to add term: {e}",
        )


@router.delete("/vocabulary/{term_id}", summary="Delete a custom vocabulary term")
async def delete_vocabulary(term_id: int) -> Dict[str, Any]:
    """Delete a custom vocabulary entry by ID."""
    deleted = await CustomVocabService.delete_term(term_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Term ID {term_id} not found.",
        )
    return {"status": "success", "deleted_id": term_id}
