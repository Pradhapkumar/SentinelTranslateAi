"""
Application Startup & Shutdown — SentinelTranslate AI
======================================================
Handles model warmup, database initialization, and logger setup.
All AI models are loaded as singletons during startup to avoid
repeated initialization during request handling.
"""

import sys
from loguru import logger

from app.core.config import settings
from app.database.session import init_db
from app.ocr.paddle_ocr import OCREngine
from app.language.detector import LanguageDetector
from app.translation.translator import Translator
from app.knowledge.vocabulary import VocabularyManager
from app.context.cultural import CulturalContextEngine
from app.ner.extractor import NERExtractor
from app.cache.translation_memory import TranslationMemory


def _configure_logging() -> None:
    """Configure Loguru with rotating file handlers."""
    logger.remove()  # Remove default handler

    log_dir = settings.LOG_DIR
    fmt = (
        "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> — "
        "<level>{message}</level>"
    )

    # Console (stdout)
    logger.add(sys.stdout, format=fmt, level="INFO", colorize=True)

    # System log
    logger.add(
        log_dir / "system.log",
        format=fmt,
        level="INFO",
        rotation=settings.LOG_ROTATION,
        retention=settings.LOG_RETENTION,
        compression=settings.LOG_COMPRESSION,
        enqueue=True,
    )

    # Error log
    logger.add(
        log_dir / "error.log",
        format=fmt,
        level="ERROR",
        rotation=settings.LOG_ROTATION,
        retention=settings.LOG_RETENTION,
        compression=settings.LOG_COMPRESSION,
        enqueue=True,
    )

    # Performance log
    logger.add(
        log_dir / "performance.log",
        format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {message}",
        level="DEBUG",
        filter=lambda r: "PERF" in r["message"],
        rotation=settings.LOG_ROTATION,
        retention=settings.LOG_RETENTION,
        compression=settings.LOG_COMPRESSION,
        enqueue=True,
    )

    # Security log
    logger.add(
        log_dir / "security.log",
        format="{time:YYYY-MM-DD HH:mm:ss.SSS} | SECURITY | {message}",
        level="INFO",
        filter=lambda r: "SEC" in r["message"] or "Security" in r["message"],
        rotation=settings.LOG_ROTATION,
        retention=settings.LOG_RETENTION,
        compression=settings.LOG_COMPRESSION,
        enqueue=True,
    )

    logger.info("Logging configured ✓")


async def startup_handler() -> None:
    """
    Run on application startup.
    Order matters: DB first, then models (they may write to DB on first load).
    """
    _configure_logging()

    logger.info("=" * 60)
    logger.info("  SentinelTranslate AI — Backend Starting Up")
    logger.info("  100% Offline | No internet required")
    logger.info("=" * 60)

    # 1. Database
    logger.info("Initializing database...")
    await init_db()
    logger.info("Database ready ✓")

    # 2. Translation Memory (SQLite-backed)
    logger.info("Loading translation memory...")
    await TranslationMemory.initialize()
    logger.info("Translation memory ready ✓")

    # 3. OCR Engine
    logger.info("Warming up OCR engine (PaddleOCR)...")
    OCREngine.get_instance()
    logger.info("OCR engine ready ✓")

    # 4. Language Detector
    logger.info("Loading language detection model (FastText)...")
    LanguageDetector.get_instance()
    logger.info("Language detector ready ✓")

    # 5. Vocabulary / Knowledge Base
    logger.info("Loading domain vocabulary...")
    VocabularyManager.get_instance()
    logger.info("Vocabulary manager ready ✓")

    # 6. Cultural Context
    logger.info("Loading cultural context engine...")
    CulturalContextEngine.get_instance()
    logger.info("Cultural context engine ready ✓")

    # 7. NER Extractor
    logger.info("Loading NER model (spaCy)...")
    NERExtractor.get_instance()
    logger.info("NER extractor ready ✓")

    # 8. Translation Engine (largest — load last)
    logger.info("Loading translation engines (IndicTrans2 + NLLB)...")
    logger.info("  Note: First run downloads models (~2-4 GB). Subsequent runs use cache.")
    Translator.get_instance()
    logger.info("Translation engines ready ✓")

    logger.info("=" * 60)
    logger.info("  All systems operational — Ready to serve requests")
    logger.info(f"  API:  http://{settings.HOST}:{settings.PORT}{settings.API_V1_PREFIX}")
    logger.info(f"  Docs: http://{settings.HOST}:{settings.PORT}/docs")
    logger.info("=" * 60)


async def shutdown_handler() -> None:
    """Run on application shutdown — cleanup and teardown."""
    logger.info("Shutting down SentinelTranslate AI...")

    # Clear temp directory
    import shutil
    temp_dir = settings.TEMP_DIR
    if temp_dir.exists():
        for f in temp_dir.iterdir():
            try:
                if f.is_file():
                    # Secure overwrite
                    size = f.stat().st_size
                    with open(f, "r+b") as fh:
                        fh.write(b"\x00" * size)
                    f.unlink()
            except Exception as e:
                logger.warning(f"Could not securely delete temp file {f}: {e}")

    logger.info("Temp files cleared ✓")
    logger.info("SentinelTranslate AI shutdown complete.")
