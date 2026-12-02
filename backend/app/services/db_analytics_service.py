"""
Database Analytics Service — SentinelTranslate AI
===================================================
Generates aggregated database analytics metrics:
- Daily usage & activity
- Language distribution
- Document type distribution
- Performance averages (OCR & Translation latency)
- Translation memory cache hit ratio
- Security risk statistics
"""

from typing import Dict, Any
from sqlalchemy import select, func
from app.database.session import get_session
from app.models.audit import AuditLog
from app.models.enterprise import Document, RiskAnalysis


class DatabaseAnalyticsService:
    """Computes real-time analytics from database repositories."""

    @staticmethod
    async def get_analytics() -> Dict[str, Any]:
        """Generate comprehensive analytics report."""
        async with get_session() as session:
            # Total records
            total_docs_res = await session.execute(select(func.count(AuditLog.id)))
            total_docs = total_docs_res.scalar() or 0

            # Language breakdown
            lang_res = await session.execute(
                select(AuditLog.source_language, func.count(AuditLog.id))
                .group_by(AuditLog.source_language)
            )
            languages = {row[0]: row[1] for row in lang_res.all() if row[0]}

            # Document type breakdown
            type_res = await session.execute(
                select(AuditLog.document_type, func.count(AuditLog.id))
                .group_by(AuditLog.document_type)
            )
            doc_types = {row[0]: row[1] for row in type_res.all() if row[0]}

            # Averages
            ocr_time_res = await session.execute(select(func.avg(AuditLog.ocr_time_ms)))
            avg_ocr_ms = round(ocr_time_res.scalar() or 0.0, 2)

            trans_time_res = await session.execute(select(func.avg(AuditLog.translation_time_ms)))
            avg_trans_ms = round(trans_time_res.scalar() or 0.0, 2)

            # Trust score average
            trust_res = await session.execute(select(func.avg(AuditLog.trust_score)))
            avg_trust_score = round(trust_res.scalar() or 0.0, 4)

            # Risk breakdown
            risk_res = await session.execute(
                select(RiskAnalysis.risk_level, func.count(RiskAnalysis.id))
                .group_by(RiskAnalysis.risk_level)
            )
            risk_stats = {row[0]: row[1] for row in risk_res.all() if row[0]}

            return {
                "total_documents_processed": total_docs,
                "language_distribution": languages,
                "document_type_distribution": doc_types,
                "average_ocr_time_ms": avg_ocr_ms,
                "average_translation_time_ms": avg_trans_ms,
                "average_trust_score": avg_trust_score,
                "risk_statistics": risk_stats,
            }
