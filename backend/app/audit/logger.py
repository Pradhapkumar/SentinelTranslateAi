"""
Audit Logger — SentinelTranslate AI
=====================================
Writes audit trail entries to the database.
NEVER stores document content — only metadata.
"""

from datetime import datetime, timezone
from typing import Optional

from loguru import logger

from app.database.session import get_session
from app.models.audit import AuditLog


class AuditLogger:
    """Async audit trail writer."""

    @staticmethod
    async def log(
        session_id: str,
        filename: str,
        file_extension: str,
        source_language: Optional[str] = None,
        document_type: Optional[str] = None,
        ocr_used: bool = False,
        file_size_kb: Optional[float] = None,
        ocr_time_ms: Optional[float] = None,
        lang_detect_time_ms: Optional[float] = None,
        translation_time_ms: Optional[float] = None,
        total_time_ms: Optional[float] = None,
        ocr_confidence: Optional[float] = None,
        lang_confidence: Optional[float] = None,
        translation_quality: Optional[float] = None,
        trust_score: Optional[float] = None,
        status: str = "success",
        error_code: Optional[str] = None,
    ) -> None:
        """Write a single audit log entry. Content is NEVER stored."""
        try:
            async with get_session() as session:
                entry = AuditLog(
                    session_id=session_id,
                    filename_hash=AuditLog.hash_filename(filename),
                    file_extension=file_extension,
                    file_size_kb=file_size_kb,
                    source_language=source_language,
                    target_language="English",
                    document_type=document_type,
                    ocr_used=ocr_used,
                    ocr_time_ms=ocr_time_ms,
                    lang_detect_time_ms=lang_detect_time_ms,
                    translation_time_ms=translation_time_ms,
                    total_time_ms=total_time_ms,
                    ocr_confidence=ocr_confidence,
                    lang_confidence=lang_confidence,
                    translation_quality=translation_quality,
                    trust_score=trust_score,
                    status=status,
                    error_code=error_code,
                )
                session.add(entry)
                logger.debug(f"Audit log written: session={session_id}, status={status}")
        except Exception as e:
            # Audit failures should not crash the pipeline
            logger.error(f"Audit log write failed: {e}")

    @staticmethod
    async def get_history(
        limit: int = 50,
        offset: int = 0,
        status_filter: Optional[str] = None,
    ) -> list[dict]:
        """Retrieve audit log entries as dicts (no sensitive content)."""
        from sqlalchemy import select, desc

        async with get_session() as session:
            query = select(AuditLog).order_by(desc(AuditLog.timestamp))

            if status_filter:
                query = query.where(AuditLog.status == status_filter)

            query = query.offset(offset).limit(limit)
            result = await session.execute(query)
            entries = result.scalars().all()

        return [
            {
                "id": e.id,
                "timestamp": e.timestamp.isoformat() if e.timestamp else None,
                "session_id": e.session_id,
                "file_extension": e.file_extension,
                "file_size_kb": e.file_size_kb,
                "source_language": e.source_language,
                "target_language": e.target_language,
                "document_type": e.document_type,
                "ocr_used": e.ocr_used,
                "ocr_time_ms": e.ocr_time_ms,
                "lang_detect_time_ms": e.lang_detect_time_ms,
                "translation_time_ms": e.translation_time_ms,
                "total_time_ms": e.total_time_ms,
                "ocr_confidence": e.ocr_confidence,
                "lang_confidence": e.lang_confidence,
                "translation_quality": e.translation_quality,
                "trust_score": e.trust_score,
                "status": e.status,
                "error_code": e.error_code,
            }
            for e in entries
        ]

    @staticmethod
    async def get_performance_metrics() -> dict:
        """Compute aggregate performance metrics from audit log."""
        from sqlalchemy import select, func, Integer

        async with get_session() as session:
            result = await session.execute(
                select(
                    func.count(AuditLog.id).label("total"),
                    func.avg(AuditLog.ocr_time_ms).label("avg_ocr"),
                    func.avg(AuditLog.lang_detect_time_ms).label("avg_lang"),
                    func.avg(AuditLog.translation_time_ms).label("avg_trans"),
                    func.avg(AuditLog.total_time_ms).label("avg_total"),
                    func.sum(
                        (AuditLog.status == "success").cast(Integer)
                    ).label("successes"),
                )
            )
            row = result.one()

        return {
            "total_documents_processed": row.total or 0,
            "avg_ocr_time_ms": round(row.avg_ocr, 2) if row.avg_ocr else None,
            "avg_lang_detect_time_ms": round(row.avg_lang, 2) if row.avg_lang else None,
            "avg_translation_time_ms": round(row.avg_trans, 2) if row.avg_trans else None,
            "avg_total_time_ms": round(row.avg_total, 2) if row.avg_total else None,
        }
