"""
Enterprise ORM Models — SentinelTranslate AI
==============================================
Normalized relational models for document intelligence, OCR, translation,
security risk analysis, NER entities, keywords, summaries, insights, audit logs, and metrics.
Fully compatible with SQLite and PostgreSQL.
"""

from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    JSON,
    Index,
)
from sqlalchemy.orm import relationship

from app.database.session import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Document(Base):
    """Base document metadata entity."""

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    filename = Column(String(255), nullable=False, index=True)
    document_type = Column(String(64), nullable=False, index=True)
    language = Column(String(32), nullable=False, index=True)
    page_count = Column(Integer, default=1, nullable=False)
    file_size = Column(Integer, default=0, nullable=False)  # in bytes
    processing_time = Column(Float, default=0.0, nullable=False)
    created_at = Column(DateTime(timezone=True), default=_utcnow, nullable=False, index=True)

    # Relationships
    ocr_results = relationship("OCRResult", back_populates="document", cascade="all, delete-orphan")
    translations = relationship("Translation", back_populates="document", cascade="all, delete-orphan")
    summaries = relationship("Summary", back_populates="document", cascade="all, delete-orphan")
    keywords = relationship("Keyword", back_populates="document", cascade="all, delete-orphan")
    entities = relationship("Entity", back_populates="document", cascade="all, delete-orphan")
    risk_analyses = relationship("RiskAnalysis", back_populates="document", cascade="all, delete-orphan")
    insights = relationship("Insight", back_populates="document", cascade="all, delete-orphan")


class OCRResult(Base):
    """Page-level OCR outputs."""

    __tablename__ = "ocr_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    page_number = Column(Integer, default=1, nullable=False)
    ocr_text = Column(Text, default="")
    ocr_quality = Column(Float, default=0.0)
    bounding_boxes = Column(JSON, default=list)
    processing_time = Column(Float, default=0.0)

    document = relationship("Document", back_populates="ocr_results")


class Translation(Base):
    """Translation execution records."""

    __tablename__ = "translations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    source_language = Column(String(32), nullable=False)
    target_language = Column(String(32), default="eng_Latn", nullable=False)
    translated_text = Column(Text, default="")
    translation_model = Column(String(64), nullable=False)
    translation_quality = Column(Float, default=0.0)
    cache_hit = Column(Boolean, default=False, nullable=False)

    document = relationship("Document", back_populates="translations")


class Summary(Base):
    """Document summary records."""

    __tablename__ = "summaries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    short_summary = Column(Text, default="")
    detailed_summary = Column(Text, default="")
    key_points = Column(JSON, default=list)

    document = relationship("Document", back_populates="summaries")


class Keyword(Base):
    """Extracted document keywords."""

    __tablename__ = "keywords"

    id = Column(Integer, primary_key=True, autoincrement=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    keyword = Column(String(128), nullable=False, index=True)
    category = Column(String(64), default="general")
    confidence = Column(Float, default=1.0)

    document = relationship("Document", back_populates="keywords")


class Entity(Base):
    """Extracted NER entities."""

    __tablename__ = "entities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    entity = Column(String(255), nullable=False)
    entity_type = Column(String(64), nullable=False, index=True)
    confidence = Column(Float, default=1.0)

    document = relationship("Document", back_populates="entities")


class RiskAnalysis(Base):
    """Security risk assessment classification."""

    __tablename__ = "risk_analysis"

    id = Column(Integer, primary_key=True, autoincrement=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    risk_level = Column(String(32), nullable=False, index=True)
    reason = Column(Text, default="")
    flagged_terms = Column(JSON, default=list)

    document = relationship("Document", back_populates="risk_analyses")


class Insight(Base):
    """AI intelligence insight statements."""

    __tablename__ = "insights"

    id = Column(Integer, primary_key=True, autoincrement=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, default="")
    severity = Column(String(32), default="info")

    document = relationship("Document", back_populates="insights")


class OperationalAuditLog(Base):
    """Operational security audit log."""

    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime(timezone=True), default=_utcnow, nullable=False, index=True)
    action = Column(String(128), nullable=False)
    username = Column(String(64), default="system", nullable=False)
    processing_time = Column(Float, default=0.0)
    status = Column(String(32), default="success", nullable=False)


class SystemMetric(Base):
    """System health performance metrics log."""

    __tablename__ = "system_metrics"

    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime(timezone=True), default=_utcnow, nullable=False, index=True)
    cpu = Column(Float, default=0.0)
    ram = Column(Float, default=0.0)
    disk = Column(Float, default=0.0)
    cache_usage = Column(Float, default=0.0)
    processing_speed = Column(Float, default=0.0)
