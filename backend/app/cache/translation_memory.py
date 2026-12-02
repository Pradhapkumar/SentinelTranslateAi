"""
Translation Memory Cache — SentinelTranslate AI
=================================================
SQLite-backed exact-match translation cache.
Avoids redundant model inference for repeated documents.

Cache key = SHA-256(source_lang + ":" + source_text)
"""

import time
from typing import Optional

from loguru import logger
from sqlalchemy import select, update

from app.database.session import get_session
from app.models.audit import TranslationCache


class TranslationMemory:
    """
    Translation Memory with SQLite persistence.
    Async singleton initialized during startup.
    """

    _initialized: bool = False

    @classmethod
    async def initialize(cls) -> None:
        """Warm up — verify DB connection."""
        async with get_session() as session:
            count = await session.execute(
                select(TranslationCache).limit(1)
            )
            _ = count.scalars().first()
        cls._initialized = True
        logger.debug("TranslationMemory initialized")

    @staticmethod
    async def get(source_lang: str, source_text: str) -> Optional[str]:
        """
        Look up cached translation.
        Returns translated text if found, None on cache miss.
        Also increments access_count and updates last_accessed.
        """
        cache_key = TranslationCache.make_cache_key(source_lang, source_text)

        async with get_session() as session:
            result = await session.execute(
                select(TranslationCache).where(
                    TranslationCache.cache_key == cache_key
                )
            )
            cached = result.scalars().first()

            if cached:
                # Reject stale/partial cache entries containing non-English native script characters
                import re
                if re.search(r'[\u0900-\u097F\u0D80-\u0DFF]', cached.translated_text):
                    logger.debug(f"Translation memory STALE (contains native script) — key={cache_key[:16]}... purging entry")
                    from sqlalchemy import delete
                    await session.execute(delete(TranslationCache).where(TranslationCache.cache_key == cache_key))
                    return None

                # Update access stats
                await session.execute(
                    update(TranslationCache)
                    .where(TranslationCache.cache_key == cache_key)
                    .values(
                        access_count=cached.access_count + 1,
                    )
                )
                logger.debug(f"Translation memory HIT — key={cache_key[:16]}...")
                return cached.translated_text

        logger.debug(f"Translation memory MISS — key={cache_key[:16]}...")
        return None

    @staticmethod
    async def put(
        source_lang: str,
        source_text: str,
        translated_text: str,
        model_used: str,
        quality_score: float,
    ) -> None:
        """Store a new translation in the cache."""
        import re
        if not translated_text or re.search(r'[\u0900-\u097F\u0D80-\u0DFF]', translated_text):
            return  # Do not cache invalid/partial native script text

        cache_key = TranslationCache.make_cache_key(source_lang, source_text)

        async with get_session() as session:
            # Check if already exists (race condition guard)
            result = await session.execute(
                select(TranslationCache).where(
                    TranslationCache.cache_key == cache_key
                )
            )
            if result.scalars().first():
                return  # Already cached

            entry = TranslationCache(
                cache_key=cache_key,
                source_lang=source_lang,
                translated_text=translated_text,
                translation_model=model_used,
                quality_score=quality_score,
            )
            session.add(entry)
            logger.debug(f"Translation memory STORED — key={cache_key[:16]}...")


    @staticmethod
    async def get_stats() -> dict:
        """Return cache statistics."""
        async with get_session() as session:
            from sqlalchemy import func
            
            count_result = await session.execute(
                select(func.count(TranslationCache.id))
            )
            total_entries = count_result.scalar() or 0

            hit_result = await session.execute(
                select(func.sum(TranslationCache.access_count))
            )
            total_hits = (hit_result.scalar() or 0) - total_entries  # subtract initial counts

            lang_result = await session.execute(
                select(TranslationCache.source_lang, func.count(TranslationCache.id))
                .group_by(TranslationCache.source_lang)
            )
            by_lang = {row[0]: row[1] for row in lang_result.all()}

        return {
            "total_entries": total_entries,
            "total_hits": max(total_hits, 0),
            "by_language": by_lang,
        }

    @staticmethod
    async def clear() -> int:
        """Clear all cache entries. Returns count of deleted entries."""
        async with get_session() as session:
            from sqlalchemy import delete
            result = await session.execute(delete(TranslationCache))
            deleted = result.rowcount
            logger.info(f"Translation memory cleared: {deleted} entries removed")
            return deleted
