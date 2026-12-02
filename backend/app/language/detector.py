"""
Language Detector — SentinelTranslate AI
==========================================
Primary: FastText lid.176.ftz (offline, 176 languages)
Fallback: Unicode codepoint range analysis for Devanagari / Sinhala

Supports detection of:
  - Nepali (npi / ne) — Devanagari script
  - Sinhala (sin / si) — Sinhala script
Returns FLORES-200 language codes for use with IndicTrans2 / NLLB.
"""

import unicodedata
from pathlib import Path
from typing import Optional
import time

from loguru import logger

from app.core.config import settings
from app.schemas.language import LanguageResult, ScriptType


# ── Unicode Ranges ──────────────────────────────────────────────────────────
DEVANAGARI_RANGE = (0x0900, 0x097F)  # Covers Nepali, Hindi, Sanskrit, Marathi
SINHALA_RANGE = (0x0D80, 0x0DFF)

# FLORES-200 language codes
LANG_CODE_MAP = {
    "ne": "npi_Deva",    # Nepali
    "npi": "npi_Deva",   # Nepali
    "si": "sin_Sinh",    # Sinhala
    "sin": "sin_Sinh",   # Sinhala
    "hi": "npi_Deva",    # Devanagari script maps to Nepali (Primary Target)
    "hin": "npi_Deva",   # Devanagari script maps to Nepali
    "en": "eng_Latn",    # English
}

LANG_DISPLAY_MAP = {
    "npi_Deva": "Nepali",
    "sin_Sinh": "Sinhala",
    "eng_Latn": "English",
}

SCRIPT_MAP = {
    "npi_Deva": ScriptType.DEVANAGARI,
    "sin_Sinh": ScriptType.SINHALA,
    "eng_Latn": ScriptType.LATIN,
}



class LanguageDetector:
    """Singleton language detection engine."""

    _instance: Optional["LanguageDetector"] = None

    def __init__(self) -> None:
        self._fasttext_model = self._load_fasttext()

    @classmethod
    def get_instance(cls) -> "LanguageDetector":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def _load_fasttext(self):
        """Load FastText lid model from local file."""
        model_path = Path(settings.FASTTEXT_MODEL_PATH)

        if not model_path.exists():
            logger.warning(
                f"FastText model not found at {model_path}. "
                "Unicode fallback will be used. "
                "Download: https://fasttext.cc/docs/en/language-identification.html"
            )
            return None

        try:
            import fasttext  # type: ignore
            model = fasttext.load_model(str(model_path))
            logger.info(f"FastText LID model loaded from {model_path}")
            return model
        except Exception as e:
            logger.error(f"Failed to load FastText: {e}")
            return None

    # ── FastText Detection ─────────────────────────────────────────────────

    def _detect_fasttext(self, text: str) -> tuple[str, float]:
        """
        Returns (flores_code, confidence).
        FastText returns '__label__xx' codes.
        """
        if self._fasttext_model is None:
            return self._detect_unicode(text)

        # FastText works better on single lines
        clean = text.replace("\n", " ").strip()
        if not clean:
            return "unknown", 0.0

        predictions = self._fasttext_model.predict(clean, k=3)
        labels, probabilities = predictions

        # Primary prediction
        raw_label = labels[0].replace("__label__", "")
        confidence = float(probabilities[0])

        # Map to FLORES code
        flores_code = LANG_CODE_MAP.get(raw_label)
        if flores_code is None:
            # Not a supported language — fallback to Unicode
            logger.debug(
                f"FastText detected '{raw_label}' which is not in target set. "
                "Falling back to Unicode analysis."
            )
            return self._detect_unicode(text)

        return flores_code, confidence

    # ── Unicode Fallback Detection ─────────────────────────────────────────

    def _detect_unicode(self, text: str) -> tuple[str, float]:
        """
        Unicode codepoint range analysis.
        Counts characters in Devanagari vs Sinhala ranges.
        Returns FLORES code and a confidence estimate.
        """
        if not text:
            return "unknown", 0.0

        devanagari_count = 0
        sinhala_count = 0
        total_chars = 0

        for char in text:
            cp = ord(char)
            if char.isalpha():
                total_chars += 1
                if DEVANAGARI_RANGE[0] <= cp <= DEVANAGARI_RANGE[1]:
                    devanagari_count += 1
                elif SINHALA_RANGE[0] <= cp <= SINHALA_RANGE[1]:
                    sinhala_count += 1

        if total_chars == 0:
            return "unknown", 0.0

        deva_ratio = devanagari_count / total_chars
        sinh_ratio = sinhala_count / total_chars

        if deva_ratio > 0.3:
            # Devanagari — likely Nepali (not Hindi — we target Nepali)
            return "npi_Deva", round(min(deva_ratio * 1.2, 0.99), 4)
        elif sinh_ratio > 0.3:
            return "sin_Sinh", round(min(sinh_ratio * 1.2, 0.99), 4)
        else:
            return "unknown", 0.0

    # ── Script Detection ───────────────────────────────────────────────────

    @staticmethod
    def detect_script(text: str) -> ScriptType:
        """Determine the dominant Unicode script block."""
        script_counts: dict[str, int] = {}
        for char in text:
            if char.isalpha():
                try:
                    script_name = unicodedata.name(char, "").split(" ")[0]
                    script_counts[script_name] = script_counts.get(script_name, 0) + 1
                except Exception:
                    pass

        if not script_counts:
            return ScriptType.UNKNOWN

        dominant = max(script_counts, key=script_counts.get)

        if dominant in ("DEVANAGARI",):
            return ScriptType.DEVANAGARI
        elif dominant in ("SINHALA",):
            return ScriptType.SINHALA
        elif dominant in ("LATIN",):
            return ScriptType.LATIN
        else:
            return ScriptType.OTHER

    # ── Public API ─────────────────────────────────────────────────────────

    def detect(self, text: str) -> LanguageResult:
        """
        Detect language of input text.
        Returns LanguageResult with FLORES code, display name, confidence, script.
        """
        t_start = time.perf_counter()

        if not text or not text.strip():
            return LanguageResult(
                flores_code="unknown",
                language_name="Unknown",
                confidence=0.0,
                script=ScriptType.UNKNOWN,
                is_supported=False,
                detection_method="none",
                processing_time_ms=0.0,
            )

        # Try FastText first
        flores_code, confidence = self._detect_fasttext(text)
        method = "fasttext" if self._fasttext_model else "unicode"

        # Additional validation with Unicode if confidence is low
        if confidence < settings.LANG_CONFIDENCE_THRESHOLD:
            unicode_code, unicode_conf = self._detect_unicode(text)
            if unicode_conf > confidence:
                flores_code = unicode_code
                confidence = unicode_conf
                method = "unicode"

        script = SCRIPT_MAP.get(flores_code, ScriptType.UNKNOWN)
        display_name = LANG_DISPLAY_MAP.get(flores_code, flores_code)
        is_supported = flores_code in settings.SUPPORTED_SOURCE_LANGS

        t_end = time.perf_counter()
        processing_ms = round((t_end - t_start) * 1000, 2)

        result = LanguageResult(
            flores_code=flores_code,
            language_name=display_name,
            confidence=round(confidence, 4),
            script=script,
            is_supported=is_supported,
            detection_method=method,
            processing_time_ms=processing_ms,
        )

        logger.debug(
            f"Language detected: {display_name} ({flores_code}) "
            f"conf={confidence:.2%} method={method}"
        )
        return result
