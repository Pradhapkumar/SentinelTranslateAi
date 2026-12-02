"""
Custom Vocabulary Service — SentinelTranslate AI
=================================================
Feature 7: CRUD service for administrator custom vocabulary terms stored in SQLite.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy import select, delete
from app.database.session import get_session
from app.models.custom_vocab import CustomVocabularyTerm
from loguru import logger


class CustomVocabService:
    """Async CRUD service for custom vocabulary management."""

    @staticmethod
    async def add_term(source_language: str, native_term: str, english_term: str, domain: str = "custom") -> Dict[str, Any]:
        async with get_session() as session:
            term = CustomVocabularyTerm(
                source_language=source_language,
                native_term=native_term.strip(),
                english_term=english_term.strip(),
                domain=domain,
            )
            session.add(term)
            await session.commit()
            await session.refresh(term)
            logger.info(f"Added custom term: {native_term} -> {english_term}")
            return {
                "id": term.id,
                "source_language": term.source_language,
                "native_term": term.native_term,
                "english_term": term.english_term,
                "domain": term.domain,
            }

    @staticmethod
    async def search_terms(query: Optional[str] = None, source_language: Optional[str] = None) -> List[Dict[str, Any]]:
        async with get_session() as session:
            stmt = select(CustomVocabularyTerm)
            if source_language:
                stmt = stmt.where(CustomVocabularyTerm.source_language == source_language)
            if query:
                stmt = stmt.where(
                    CustomVocabularyTerm.native_term.contains(query) |
                    CustomVocabularyTerm.english_term.contains(query)
                )

            result = await session.execute(stmt)
            terms = result.scalars().all()
            return [
                {
                    "id": t.id,
                    "source_language": t.source_language,
                    "native_term": t.native_term,
                    "english_term": t.english_term,
                    "domain": t.domain,
                }
                for t in terms
            ]

    @staticmethod
    async def delete_term(term_id: int) -> bool:
        async with get_session() as session:
            stmt = delete(CustomVocabularyTerm).where(CustomVocabularyTerm.id == term_id)
            result = await session.execute(stmt)
            await session.commit()
            return result.rowcount > 0
