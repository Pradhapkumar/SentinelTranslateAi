"""
Custom Vocabulary ORM Model — SentinelTranslate AI
===================================================
Feature 7: Admin-editable custom vocabulary stored in local SQLite database.
"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime
from app.database.session import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class CustomVocabularyTerm(Base):
    """Custom vocabulary entry stored in local SQLite database."""

    __tablename__ = "custom_vocabulary"

    id = Column(Integer, primary_key=True, autoincrement=True)
    source_language = Column(String(32), nullable=False, index=True)
    native_term = Column(String(255), nullable=False, index=True, unique=True)
    english_term = Column(String(255), nullable=False)
    domain = Column(String(64), default="custom", nullable=False)
    created_at = Column(DateTime(timezone=True), default=_utcnow, nullable=False)
