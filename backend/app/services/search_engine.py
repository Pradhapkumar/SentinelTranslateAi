"""
Privacy-Preserving Search Engine — SentinelTranslate AI
========================================================
Feature 12: Searches history metadata, audit logs, keywords, entities,
document types, language, and date range without storing raw document text.
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from sqlalchemy import select
from app.database.session import get_session
from app.models.audit import AuditLog
from loguru import logger


from app.models.enterprise import Document


class PrivacySearchEngine:
    """Search engine querying metadata document records."""

    @staticmethod
    async def search(
        query: Optional[str] = None,
        document_type: Optional[str] = None,
        language: Optional[str] = None,
        min_trust_score: Optional[float] = None,
        limit: int = 50,
    ) -> List[Dict[str, Any]]:
        """
        Search document records by metadata filter parameters.
        Returns matching records (metadata only, no raw text).
        """
        async with get_session() as session:
            stmt = select(Document).order_by(Document.created_at.desc())

            if document_type:
                stmt = stmt.where(Document.document_type == document_type)
            if language:
                stmt = stmt.where(Document.language == language)
            if query:
                stmt = stmt.where(
                    Document.filename.contains(query) |
                    Document.document_type.contains(query)
                )

            stmt = stmt.limit(limit)
            result = await session.execute(stmt)
            records = result.scalars().all()

            return [
                {
                    "id": r.id,
                    "timestamp": r.created_at.isoformat() if r.created_at else None,
                    "filename": r.filename,
                    "source_language": r.language,
                    "document_type": r.document_type,
                    "total_time_ms": r.processing_time,
                }
                for r in records
            ]
