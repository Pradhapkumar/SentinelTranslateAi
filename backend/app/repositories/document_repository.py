"""
Document Repository Layer — SentinelTranslate AI
=================================================
Async Repository providing CRUD operations, atomic transaction management,
and relational fetching for enterprise document entities.
"""

from typing import List, Optional, Dict, Any
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from app.database.session import get_session
from app.models.enterprise import (
    Document, OCRResult, Translation, Summary, Keyword, Entity, RiskAnalysis, Insight
)
from loguru import logger


class DocumentRepository:
    """Enterprise Data Repository for Document Intelligence."""

    @staticmethod
    async def create_document(
        filename: str,
        document_type: str,
        language: str,
        page_count: int = 1,
        file_size: int = 0,
        processing_time: float = 0.0,
    ) -> Document:
        """Create a new Document record atomically."""
        async with get_session() as session:
            doc = Document(
                filename=filename,
                document_type=document_type,
                language=language,
                page_count=page_count,
                file_size=file_size,
                processing_time=processing_time,
            )
            session.add(doc)
            await session.commit()
            await session.refresh(doc)
            return doc

    @staticmethod
    async def save_full_pipeline_results(
        document_id: int,
        ocr_text: str = "",
        ocr_quality: float = 0.0,
        translated_text: str = "",
        translation_model: str = "IndicTrans2",
        translation_quality: float = 1.0,
        summary_data: Optional[Dict[str, Any]] = None,
        keywords: Optional[List[str]] = None,
        entities: Optional[List[Dict[str, Any]]] = None,
        risk_data: Optional[Dict[str, Any]] = None,
        insights: Optional[List[str]] = None,
    ) -> bool:
        """Persist all pipeline child entity relations atomically."""
        async with get_session() as session:
            # 1. OCR Result
            if ocr_text:
                session.add(OCRResult(
                    document_id=document_id,
                    page_number=1,
                    ocr_text=ocr_text,
                    ocr_quality=ocr_quality,
                ))

            # 2. Translation
            session.add(Translation(
                document_id=document_id,
                source_language="auto",
                translated_text=translated_text,
                translation_model=translation_model,
                translation_quality=translation_quality,
            ))

            # 3. Summary
            if summary_data:
                session.add(Summary(
                    document_id=document_id,
                    short_summary=summary_data.get("short_summary", ""),
                    detailed_summary=summary_data.get("detailed_summary", ""),
                    key_points=summary_data.get("key_points", []),
                ))

            # 4. Keywords
            if keywords:
                for kw in keywords:
                    session.add(Keyword(document_id=document_id, keyword=kw))

            # 5. Entities
            if entities:
                for ent in entities:
                    session.add(Entity(
                        document_id=document_id,
                        entity=ent.get("text", ""),
                        entity_type=ent.get("entity_type", "OTHER"),
                    ))

            # 6. Risk Analysis
            if risk_data:
                session.add(RiskAnalysis(
                    document_id=document_id,
                    risk_level=risk_data.get("risk_level", "Low Risk"),
                    reason=risk_data.get("explanation", ""),
                    flagged_terms=risk_data.get("flagged_terms", []),
                ))

            # 7. Insights
            if insights:
                for ins in insights:
                    session.add(Insight(
                        document_id=document_id,
                        title="AI Insight",
                        description=ins,
                    ))

            await session.commit()
            return True

    @staticmethod
    async def get_document_with_relations(document_id: int) -> Optional[Document]:
        """Fetch document along with all related child entities."""
        async with get_session() as session:
            stmt = (
                select(Document)
                .options(
                    selectinload(Document.ocr_results),
                    selectinload(Document.translations),
                    selectinload(Document.summaries),
                    selectinload(Document.keywords),
                    selectinload(Document.entities),
                    selectinload(Document.risk_analyses),
                    selectinload(Document.insights),
                )
                .where(Document.id == document_id)
            )
            result = await session.execute(stmt)
            return result.scalar_one_or_none()
