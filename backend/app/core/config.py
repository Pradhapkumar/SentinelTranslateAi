"""
Core Configuration — SentinelTranslate AI
==========================================
All application settings are defined here using Pydantic BaseSettings.
Values can be overridden via environment variables or a .env file.
"""

import os
from pathlib import Path
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict

# Protobuf compatibility workaround for PaddleOCR / PaddlePaddle on Python 3.10+
os.environ.setdefault("PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION", "python")


# ── Project Paths ──────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parents[2]  # backend/
DATA_DIR = BASE_DIR / "data"
KNOWLEDGE_DIR = DATA_DIR / "knowledge"
TEMP_DIR = BASE_DIR / "temp"
LOG_DIR = BASE_DIR / "logs"
DB_DIR = BASE_DIR / "data"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ── Paths ───────────────────────────────────────────────────────────────
    DATA_DIR: Path = DATA_DIR
    DB_DIR: Path = DB_DIR
    TEMP_DIR: Path = TEMP_DIR
    LOG_DIR: Path = LOG_DIR

    # ── Server ──────────────────────────────────────────────────────────────
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = False
    API_V1_PREFIX: str = "/api/v1"

    # ── CORS ────────────────────────────────────────────────────────────────
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://localhost:8000",
        "http://localhost:8001",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
        "http://127.0.0.1:8001",
        "*",
    ]


    # ── Database ────────────────────────────────────────────────────────────
    DATABASE_URL: str = f"sqlite+aiosqlite:///{DB_DIR / 'sentinel.db'}"

    # ── File Upload ─────────────────────────────────────────────────────────
    MAX_FILE_SIZE_MB: int = 50
    ALLOWED_EXTENSIONS: List[str] = [".pdf", ".png", ".jpg", ".jpeg", ".txt", ".docx"]
    ALLOWED_MIME_TYPES: List[str] = [
        "application/pdf",
        "image/png",
        "image/jpeg",
        "text/plain",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ]

    # ── OCR ─────────────────────────────────────────────────────────────────
    OCR_DPI: int = 150
    OCR_MAX_PAGES: int = 5
    OCR_HIGH_CONFIDENCE_THRESHOLD: float = 0.95
    OCR_LOW_CONFIDENCE_THRESHOLD: float = 0.90
    OCR_MAX_IMAGE_DIMENSION: int = 3000  # pixels — downscale if larger

    # ── Translation ─────────────────────────────────────────────────────────
    INDICTRANS2_MODEL: str = "ai4bharat/indictrans2-indic-en-1B"
    NLLB_MODEL: str = "facebook/nllb-200-distilled-600M"
    TRANSLATION_MAX_LENGTH: int = 512  # tokens per chunk
    TRANSLATION_BATCH_SIZE: int = 4

    # ── Language Detection ───────────────────────────────────────────────────
    FASTTEXT_MODEL_PATH: str = str(DATA_DIR / "fasttext" / "lid.176.ftz")
    LANG_CONFIDENCE_THRESHOLD: float = 0.70

    # ── Supported Languages ──────────────────────────────────────────────────
    SUPPORTED_SOURCE_LANGS: List[str] = ["npi_Deva", "sin_Sinh"]  # FLORES codes
    SUPPORTED_LANG_NAMES: List[str] = ["Nepali", "Sinhala"]
    TARGET_LANG: str = "eng_Latn"

    # ── Temp File Security ───────────────────────────────────────────────────
    TEMP_DIR: Path = TEMP_DIR
    AUTO_DELETE_TEMP: bool = True
    SECURE_OVERWRITE_PASSES: int = 1

    # ── Logging ──────────────────────────────────────────────────────────────
    LOG_DIR: Path = LOG_DIR
    LOG_ROTATION: str = "10 MB"
    LOG_RETENTION: str = "7 days"
    LOG_COMPRESSION: str = "gz"

    # ── Knowledge Base ────────────────────────────────────────────────────────
    KNOWLEDGE_DIR: Path = KNOWLEDGE_DIR
    VOCAB_DOMAINS: List[str] = [
        "government", "legal", "defense", "tourism",
        "culture", "education", "military", "historical",
        "medical", "finance",
    ]

    # ── Quality Thresholds ────────────────────────────────────────────────────
    TRUST_SCORE_OCR_WEIGHT: float = 0.35
    TRUST_SCORE_LANG_WEIGHT: float = 0.25
    TRUST_SCORE_TRANS_WEIGHT: float = 0.40

    # ── NER ───────────────────────────────────────────────────────────────────
    SPACY_MODEL: str = "en_core_web_sm"


# Singleton instance
settings = Settings()

# Ensure critical directories exist
for d in [TEMP_DIR, LOG_DIR, DATA_DIR, KNOWLEDGE_DIR, DATA_DIR / "fasttext"]:
    d.mkdir(parents=True, exist_ok=True)
