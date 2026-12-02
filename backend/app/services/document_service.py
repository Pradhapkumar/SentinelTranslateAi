"""
Document Service — SentinelTranslate AI
=========================================
Orchestrates the full document processing pipeline:

  Upload → Type Detection → OCR (if needed) → Language Detection
  → Translation Memory Check → Vocabulary Injection → Translation
  → Cultural Context → NER → Quality Scoring → Audit Log

This is the central coordinator that ties all services together.
"""

import time
import uuid
from pathlib import Path
from typing import Optional

from loguru import logger

from app.services.pdf_service import PDFService
from app.services.quality_service import QualityService
from app.services.document_analyzer import DocumentAnalyzer
from app.services.document_classifier import DocumentClassifier
from app.services.intelligence.summarizer import DocumentSummarizer
from app.services.intelligence.risk_analyzer import RiskAnalyzer
from app.services.intelligence.entity_graph import EntityGraphBuilder
from app.services.intelligence.explainable_ai import ExplainableAIEngine
from app.services.intelligence.insights_engine import InsightsEngine
from app.ocr.paddle_ocr import OCREngine
from app.ocr.error_correction import OCRErrorCorrector
from app.language.detector import LanguageDetector
from app.translation.translator import Translator
from app.cache.translation_memory import TranslationMemory
from app.context.cultural import CulturalContextEngine
from app.knowledge.vocabulary import VocabularyManager
from app.knowledge.term_engine import TermExplanationEngine
from app.ner.extractor import NERExtractor
from app.audit.logger import AuditLogger
from app.schemas.translate import FullPipelineResponse
from app.schemas.upload import DocumentType


class DocumentService:
    """Full document processing pipeline orchestrator."""

    @staticmethod
    async def process_document(
        file_path: Path,
        document_type: DocumentType,
        job_id: str,
        domain: Optional[str] = None,
    ) -> FullPipelineResponse:
        """
        Run the complete pipeline on an uploaded document.
        Returns a fully populated FullPipelineResponse.
        """
        t_total_start = time.perf_counter()

        # ── Step 1: Text Extraction ─────────────────────────────────────────
        ocr_text = ""
        ocr_confidence = None
        ocr_needs_review = None
        ocr_time_ms = None
        ocr_was_used = False
        pages_processed = 1

        if document_type == DocumentType.PDF:
            t_ocr = time.perf_counter()
            text, ocr_result, ocr_was_used, pages_processed = await PDFService.process_pdf(file_path)
            ocr_time_ms = round((time.perf_counter() - t_ocr) * 1000, 2)

            ocr_text = text
            if ocr_result:
                ocr_confidence = ocr_result.avg_confidence
                ocr_needs_review = ocr_result.needs_review
                logger.info(f"PDF OCR complete: conf={ocr_confidence:.2%}")

        elif document_type == DocumentType.IMAGE:
            t_ocr = time.perf_counter()
            ocr_engine = OCREngine.get_instance()
            ocr_result = await ocr_engine.ocr_image(file_path)
            ocr_time_ms = round((time.perf_counter() - t_ocr) * 1000, 2)

            ocr_text = ocr_result.full_text
            ocr_confidence = ocr_result.avg_confidence
            ocr_needs_review = ocr_result.needs_review
            ocr_was_used = True
            logger.info(f"Image OCR complete: conf={ocr_confidence:.2%}")

        elif document_type == DocumentType.TXT:
            ocr_text = file_path.read_text(encoding="utf-8", errors="replace")
            ocr_was_used = False

        elif document_type == DocumentType.DOCX:
            ocr_text = DocumentService._extract_docx(file_path)
            ocr_was_used = False

        if not ocr_text.strip():
            raise ValueError("No text could be extracted from the document.")

        # Post-OCR error correction
        ocr_text = OCRErrorCorrector.correct(ocr_text)

        words_processed = len(ocr_text.split())

        # Document classification
        classification_result = DocumentClassifier.classify(ocr_text)
        logger.info(f"Document category: {classification_result['category']} (conf={classification_result['confidence']})")

        # ── Step 2: Language Detection ──────────────────────────────────────
        t_lang = time.perf_counter()
        detector = LanguageDetector.get_instance()
        lang_result = detector.detect(ocr_text)
        lang_time_ms = round((time.perf_counter() - t_lang) * 1000, 2)

        logger.info(
            f"Language: {lang_result.language_name} ({lang_result.flores_code}) "
            f"conf={lang_result.confidence:.2%}"
        )

        # ── Step 2.5: Enforce Language Support (Primary Objective) ─────────
        supported_codes = {"npi_Deva", "sin_Sinh"}
        is_supported_lang = lang_result.flores_code in supported_codes or lang_result.language_name in {"Nepali", "Sinhala"}

        if not is_supported_lang:
            unsupported_msg = "This prototype currently supports only Nepali and Sinhala documents."
            t_total_ms = round((time.perf_counter() - t_total_start) * 1000, 2)

            return FullPipelineResponse(
                status="unsupported_language",
                job_id=job_id,
                ocr_used=ocr_was_used,
                ocr_text=ocr_text,
                ocr_confidence=ocr_confidence,
                ocr_needs_review=ocr_needs_review,
                source_language=lang_result.language_name,
                source_language_code=lang_result.flores_code,
                language_confidence=lang_result.confidence,
                translated_text=unsupported_msg,
                translation_model="none",
                translation_quality=0.0,
                translation_memory_hit=False,
                vocabulary_terms=[],
                cultural_notes=[],
                specialized_terms={},
                term_explanations=[],
                pages_processed=pages_processed,
                words_processed=words_processed,
                message=unsupported_msg,
                entities=[],
                trust_score=0.0,
                ocr_quality_score=None,
                summary={"summary": unsupported_msg},
                risk_analysis={"risk_level": "Unknown", "score": 0.0},
                entity_graph={"nodes": [], "edges": []},
                insights=[unsupported_msg],
                xai_explanations={},
                ocr_time_ms=ocr_time_ms,
                lang_detect_time_ms=lang_time_ms,
                translation_time_ms=0.0,
                total_time_ms=t_total_ms,
            )

        # ── Step 3: Translation Memory Check ───────────────────────────────
        cached_translation = await TranslationMemory.get(
            lang_result.flores_code, ocr_text
        )
        translation_memory_hit = cached_translation is not None

        # ── Step 4: Cultural Context & Specialized Term Engine ──────────────
        cultural_engine = CulturalContextEngine.get_instance()
        cultural_notes = cultural_engine.get_cultural_notes(
            ocr_text, lang_result.flores_code
        )

        term_engine = TermExplanationEngine.get_instance()
        specialized_terms, term_explanations = term_engine.process(
            ocr_text, lang_result.flores_code
        )

        # ── Step 5: Translation ─────────────────────────────────────────────
        t_trans = time.perf_counter()

        if translation_memory_hit:
            translated_text = cached_translation
            translation_model = "cache"
            translation_quality = 0.95
            vocab_terms: list[str] = []
        else:
            translator = Translator.get_instance()
            trans_result = await translator.translate(
                text=ocr_text,
                source_lang=lang_result.flores_code,
                domain=domain,
            )
            translated_text = trans_result.translated_text
            translation_model = trans_result.model_used
            translation_quality = trans_result.quality_score
            vocab_terms = trans_result.vocabulary_terms_applied

            if translated_text and translation_quality > 0.7:
                await TranslationMemory.put(
                    source_lang=lang_result.flores_code,
                    source_text=ocr_text,
                    translated_text=translated_text,
                    model_used=translation_model,
                    quality_score=translation_quality,
                )

        trans_time_ms = round((time.perf_counter() - t_trans) * 1000, 2)

        # ── Step 6: NER on Translated Text ──────────────────────────────────
        ner_extractor = NERExtractor.get_instance()
        ner_result = ner_extractor.extract(translated_text)
        entities = [ent.model_dump() for ent in ner_result.entities]

        # ── Step 7: Quality Scoring ──────────────────────────────────────────
        ocr_quality = (
            QualityService.compute_ocr_quality(ocr_confidence)
            if ocr_confidence is not None else None
        )
        trust_score = QualityService.compute_trust_score(
            ocr_quality,
            lang_result.confidence,
            translation_quality,
        )

        # ── Step 7.5: Intelligence & XAI Features ───────────────────────────
        summary_result = DocumentSummarizer.summarize(translated_text)
        risk_result = RiskAnalyzer.analyze_risk(translated_text)
        graph_result = EntityGraphBuilder.build_graph(entities)
        insights_list = InsightsEngine.generate_insights(
            category=classification_result.get("category", "Government Notice"),
            entities=entities,
            risk_level=risk_result.get("risk_level", "Low Risk"),
            trust_score=trust_score,
            ocr_used=ocr_was_used,
            specialized_terms=specialized_terms,
        )
        xai_explanations = ExplainableAIEngine.explain(
            ocr_confidence=ocr_confidence,
            source_language=lang_result.language_name,
            translation_model=translation_model,
            trust_score=trust_score,
            ocr_used=ocr_was_used,
        )

        t_total_ms = round((time.perf_counter() - t_total_start) * 1000, 2)

        # ── Step 8: Audit Log ────────────────────────────────────────────────
        await AuditLogger.log(
            session_id=job_id,
            filename=file_path.name,
            file_extension=file_path.suffix,
            file_size_kb=file_path.stat().st_size / 1024 if file_path.exists() else 0,
            source_language=lang_result.language_name,
            document_type=document_type.value,
            ocr_used=ocr_was_used,
            ocr_time_ms=ocr_time_ms,
            lang_detect_time_ms=lang_time_ms,
            translation_time_ms=trans_time_ms,
            total_time_ms=t_total_ms,
            ocr_confidence=ocr_confidence,
            lang_confidence=lang_result.confidence,
            translation_quality=translation_quality,
            trust_score=trust_score,
            status="success",
        )

        logger.info(
            f"[PERF] PIPELINE job={job_id} "
            f"ocr={ocr_time_ms}ms lang={lang_time_ms}ms "
            f"trans={trans_time_ms}ms total={t_total_ms}ms "
            f"trust={trust_score:.2%}"
        )

        return FullPipelineResponse(
            status="success",
            job_id=job_id,
            ocr_used=ocr_was_used,
            ocr_text=ocr_text,
            ocr_confidence=ocr_confidence,
            ocr_needs_review=ocr_needs_review,
            source_language=lang_result.language_name,
            source_language_code=lang_result.flores_code,
            language_confidence=lang_result.confidence,
            translated_text=translated_text,
            translation_model=translation_model,
            translation_quality=translation_quality,
            translation_memory_hit=translation_memory_hit,
            vocabulary_terms=vocab_terms,
            cultural_notes=[n for n in cultural_notes],
            specialized_terms=specialized_terms,
            term_explanations=term_explanations,
            pages_processed=pages_processed,
            words_processed=words_processed,
            message=None,
            entities=entities,
            trust_score=trust_score,
            ocr_quality_score=ocr_quality,
            summary=summary_result,
            risk_analysis=risk_result,
            entity_graph=graph_result,
            insights=insights_list,
            xai_explanations=xai_explanations,
            ocr_time_ms=ocr_time_ms,
            lang_detect_time_ms=lang_time_ms,
            translation_time_ms=trans_time_ms,
            total_time_ms=t_total_ms,
        )

    @staticmethod
    def _extract_docx(path: Path) -> str:
        """Extract text from DOCX maintaining paragraph structure."""
        try:
            from docx import Document  # type: ignore
            doc = Document(str(path))
            paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
            return "\n\n".join(paragraphs)
        except Exception as e:
            logger.error(f"DOCX extraction failed: {e}")
            return ""
