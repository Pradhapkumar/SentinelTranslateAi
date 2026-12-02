"""
History API — /api/v1/history
===============================
Paginated audit log retrieval.
No document content is ever returned — metadata only.
"""

from typing import Optional
from fastapi import APIRouter, Query
from pydantic import BaseModel

from app.audit.logger import AuditLogger

router = APIRouter()


class HistoryResponse(BaseModel):
    status: str = "success"
    total: int
    limit: int
    offset: int
    entries: list[dict]


@router.get(
    "/history",
    response_model=HistoryResponse,
    summary="Retrieve translation history (metadata only)",
)
async def get_history(
    limit: int = Query(default=50, ge=1, le=200, description="Number of records to return"),
    offset: int = Query(default=0, ge=0, description="Pagination offset"),
    status: Optional[str] = Query(default=None, description="Filter by status: success | error | partial"),
) -> HistoryResponse:
    """
    Retrieve paginated audit history.

    Returns processing metadata only — no document content.
    Includes timing, quality scores, language, and status.
    """
    entries = await AuditLogger.get_history(
        limit=limit,
        offset=offset,
        status_filter=status,
    )
    return HistoryResponse(
        total=len(entries),
        limit=limit,
        offset=offset,
        entries=entries,
    )
