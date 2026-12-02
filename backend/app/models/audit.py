"""
ORM Models — SentinelTranslate AI
====================================
SQLAlchemy models for audit log and translation memory cache.
IMPORTANT: Document content is NEVER stored. Only metadata.
"""

import hashlib
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    Integer,
    String,
    Text,
    Index,
)
from sqlalchemy.sql import func

from app.database.session import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


# ── Audit Log ──────────────────────────────────────────────────────────────
class AuditLog(Base):
    """
    Records metadata about every document processed.
    Content (text) is NEVER stored — only processing metadata.
    """
    __tablename__ = "audit_log"

    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime(timezone=True), default=_utcnow, nullable=False)
    session_id = Column(String(64), nullable=False, index=True)

    # File metadata (no content, no full path)
    filename_hash = Column(String(64), nullable=False)  # SHA-256 of filename
    file_extension = Column(String(10), nullable=False)
    file_size_kb = Column(Float, nullable=True)

    # Processing results
    source_language = Column(String(50), nullable=True)
    target_language = Column(String(50), default="English")
    document_type = Column(String(50), nullable=True)  # pdf/image/txt/docx
    ocr_used = Column(Boolean, default=False)

    # Timing (milliseconds)
    ocr_time_ms = Column(Float, nullable=True)
    lang_detect_time_ms = Column(Float, nullable=True)
    translation_time_ms = Column(Float, nullable=True)
    total_time_ms = Column(Float, nullable=True)

    # Quality scores
    ocr_confidence = Column(Float, nullable=True)
    lang_confidence = Column(Float, nullable=True)
    translation_quality = Column(Float, nullable=True)
    trust_score = Column(Float, nullable=True)

    # Status
    status = Column(String(20), default="success")  # success | error | partial
    error_code = Column(String(50), nullable=True)

    __table_args__ = (
        Index("ix_audit_timestamp", "timestamp"),
        Index("ix_audit_session", "session_id"),
        Index("ix_audit_status", "status"),
    )

    @staticmethod
    def hash_filename(filename: str) -> str:
        """SHA-256 hash of filename — never store raw filenames."""
        return hashlib.sha256(filename.encode()).hexdigest()


# ── Translation Memory Cache ───────────────────────────────────────────────
class TranslationCache(Base):
    """
    Translation memory — caches (source_text_hash, source_lang) → translation.
    Enables instant exact-match lookups without model inference.
    """
    __tablename__ = "translation_cache"

    id = Column(Integer, primary_key=True, autoincrement=True)
    cache_key = Column(String(128), unique=True, nullable=False, index=True)
    # cache_key = SHA256(source_lang + ":" + source_text)

    source_lang = Column(String(50), nullable=False)
    translated_text = Column(Text, nullable=False)  # English output only
    translation_model = Column(String(50), nullable=False)

    created_at = Column(DateTime(timezone=True), default=_utcnow)
    last_accessed = Column(DateTime(timezone=True), default=_utcnow, onupdate=_utcnow)
    access_count = Column(Integer, default=1)

    quality_score = Column(Float, nullable=True)

    __table_args__ = (
        Index("ix_cache_key", "cache_key"),
        Index("ix_cache_lang", "source_lang"),
    )

    @staticmethod
    def make_cache_key(source_lang: str, source_text: str) -> str:
        """Generate deterministic cache key from language + text."""
        raw = f"{source_lang.lower()}:{source_text.strip()}"
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()
