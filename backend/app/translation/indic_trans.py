"""
IndicTrans2 Translation Engine — SentinelTranslate AI
======================================================
Wraps AI4Bharat IndicTrans2 for Nepali→English and Sinhala→English translation.
Model: ai4bharat/indictrans2-indic-en-1B (offline, HuggingFace cached)

IndicTrans2 achieves state-of-the-art results on Indic languages including
Nepali (npi_Deva) and Sinhala (sin_Sinh).
"""

import time
from typing import Optional

from loguru import logger

from app.core.config import settings


class IndicTrans2Engine:
    """
    Singleton wrapper for IndicTrans2 indic→english model.
    Lazy-loaded at first call (or during startup warmup).
    """

    _instance: Optional["IndicTrans2Engine"] = None
    _model = None
    _tokenizer = None
    _loaded: bool = False

    def __init__(self) -> None:
        self._load()

    @classmethod
    def get_instance(cls) -> "IndicTrans2Engine":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def _load(self) -> None:
        """Load IndicTrans2 model and tokenizer from HuggingFace cache (offline)."""
        try:
            from transformers import AutoModelForSeq2SeqLM, AutoTokenizer  # type: ignore
            import torch

            model_name = settings.INDICTRANS2_MODEL
            logger.info(f"Loading IndicTrans2: {model_name}")

            device = "cuda" if False else "cpu"  # CPU-only for portability

            self._tokenizer = AutoTokenizer.from_pretrained(
                model_name,
                trust_remote_code=True,
            )
            self._model = AutoModelForSeq2SeqLM.from_pretrained(
                model_name,
                trust_remote_code=True,
            ).to(device)
            self._model.eval()
            self._loaded = True
            logger.info("IndicTrans2 loaded successfully ✓")

        except Exception as e:
            logger.warning(
                f"IndicTrans2 failed to load: {e}. "
                "NLLB fallback will be used. "
                f"To fix: ensure model is cached or run: "
                f"python -c \"from transformers import AutoModel; "
                f"AutoModel.from_pretrained('{settings.INDICTRANS2_MODEL}', "
                f"trust_remote_code=True)\""
            )
            self._loaded = False

    @property
    def is_available(self) -> bool:
        return self._loaded and self._model is not None

    def _chunk_text(self, text: str, max_tokens: int = 400) -> list[str]:
        """Split text into chunks by paragraphs, respecting max token limit."""
        paragraphs = text.split("\n\n")
        chunks: list[str] = []
        current_chunk = ""

        for para in paragraphs:
            # Rough token estimate: words / 0.75
            combined = current_chunk + "\n\n" + para if current_chunk else para
            estimated_tokens = len(combined.split()) / 0.75

            if estimated_tokens > max_tokens and current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = para
            else:
                current_chunk = combined

        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        return chunks if chunks else [text]

    def translate(
        self,
        text: str,
        source_lang: str,
        target_lang: str = "eng_Latn",
    ) -> tuple[str, float]:
        """
        Translate text using IndicTrans2.
        Returns (translated_text, quality_score).
        """
        if not self.is_available:
            raise RuntimeError("IndicTrans2 not available")

        import torch

        chunks = self._chunk_text(text, max_tokens=settings.TRANSLATION_MAX_LENGTH)
        translated_chunks: list[str] = []

        for chunk in chunks:
            inputs = self._tokenizer(
                chunk,
                return_tensors="pt",
                padding=True,
                truncation=True,
                max_length=settings.TRANSLATION_MAX_LENGTH,
                src_lang=source_lang,
            )

            with torch.no_grad():
                outputs = self._model.generate(
                    **inputs,
                    forced_bos_token_id=self._tokenizer.lang_code_to_id[target_lang],
                    max_length=settings.TRANSLATION_MAX_LENGTH + 50,
                    num_beams=4,
                    early_stopping=True,
                )

            translated = self._tokenizer.batch_decode(
                outputs, skip_special_tokens=True
            )[0]
            translated_chunks.append(translated)

        full_translation = "\n\n".join(translated_chunks)

        # Quality heuristic: length ratio (1.0 = perfect ratio)
        quality = self._estimate_quality(text, full_translation, source_lang)

        return full_translation, quality

    @staticmethod
    def _estimate_quality(source: str, translated: str, source_lang: str) -> float:
        """
        Heuristic quality estimation based on:
        - Length ratio (translated should be roughly same length)
        - Character coverage
        """
        if not translated:
            return 0.0

        src_words = len(source.split())
        tgt_words = len(translated.split())

        if src_words == 0:
            return 0.0

        ratio = tgt_words / src_words
        # Good ratio for Indic→English: 0.8–1.3
        if 0.8 <= ratio <= 1.3:
            ratio_score = 1.0
        elif 0.5 <= ratio < 0.8 or 1.3 < ratio <= 1.8:
            ratio_score = 0.8
        else:
            ratio_score = 0.6

        # Check if output is all-ASCII (good for English)
        ascii_ratio = sum(1 for c in translated if ord(c) < 128) / max(len(translated), 1)
        ascii_score = min(ascii_ratio * 1.1, 1.0)

        quality = (ratio_score * 0.5 + ascii_score * 0.5)
        return round(min(quality, 0.99), 4)
