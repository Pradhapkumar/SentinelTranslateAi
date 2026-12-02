"""
NLLB Fallback Translation Engine — SentinelTranslate AI
=========================================================
Wraps Facebook NLLB-200-distilled-600M as a fallback translator.
Used when IndicTrans2 is unavailable or fails.
Model: facebook/nllb-200-distilled-600M (offline, HuggingFace cached)

NLLB supports 200+ languages including Nepali (npi_Deva) and Sinhala (sin_Sinh).
"""

from typing import Optional

from loguru import logger

from app.core.config import settings


class NLLBEngine:
    """Singleton wrapper for NLLB-200 translation model (fallback)."""

    _instance: Optional["NLLBEngine"] = None
    _model = None
    _tokenizer = None
    _loaded: bool = False

    def __init__(self) -> None:
        self._load()

    @classmethod
    def get_instance(cls) -> "NLLBEngine":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def _load(self) -> None:
        """Load NLLB model from HuggingFace cache."""
        try:
            from transformers import AutoModelForSeq2SeqLM, NllbTokenizer  # type: ignore
            import torch

            model_name = settings.NLLB_MODEL
            logger.info(f"Loading NLLB: {model_name}")

            self._tokenizer = NllbTokenizer.from_pretrained(model_name)
            self._model = AutoModelForSeq2SeqLM.from_pretrained(model_name).to("cpu")
            self._model.eval()
            self._loaded = True
            logger.info("NLLB-200 loaded successfully ✓")

        except Exception as e:
            logger.warning(
                f"NLLB failed to load: {e}. "
                "No translation fallback available. "
                f"To fix: python -c \"from transformers import AutoModel; "
                f"AutoModel.from_pretrained('{settings.NLLB_MODEL}')\""
            )
            self._loaded = False

    @property
    def is_available(self) -> bool:
        return self._loaded and self._model is not None

    def _chunk_text(self, text: str, max_tokens: int = 400) -> list[str]:
        """Split text preserving paragraph structure."""
        paragraphs = text.split("\n\n")
        chunks: list[str] = []
        current = ""

        for para in paragraphs:
            combined = current + "\n\n" + para if current else para
            if len(combined.split()) / 0.75 > max_tokens and current:
                chunks.append(current.strip())
                current = para
            else:
                current = combined

        if current.strip():
            chunks.append(current.strip())

        return chunks or [text]

    def translate(
        self,
        text: str,
        source_lang: str,
        target_lang: str = "eng_Latn",
    ) -> tuple[str, float]:
        """
        Translate text using NLLB-200.
        Returns (translated_text, quality_score).
        """
        if not self.is_available:
            raise RuntimeError("NLLB not available")

        import torch

        chunks = self._chunk_text(text, max_tokens=settings.TRANSLATION_MAX_LENGTH)
        translated_chunks: list[str] = []

        self._tokenizer.src_lang = source_lang

        for chunk in chunks:
            inputs = self._tokenizer(
                chunk,
                return_tensors="pt",
                padding=True,
                truncation=True,
                max_length=settings.TRANSLATION_MAX_LENGTH,
            )

            target_lang_id = self._tokenizer.lang_code_to_id[target_lang]

            with torch.no_grad():
                outputs = self._model.generate(
                    **inputs,
                    forced_bos_token_id=target_lang_id,
                    max_length=settings.TRANSLATION_MAX_LENGTH + 50,
                    num_beams=4,
                    early_stopping=True,
                )

            translated = self._tokenizer.batch_decode(
                outputs, skip_special_tokens=True
            )[0]
            translated_chunks.append(translated)

        full_translation = "\n\n".join(translated_chunks)

        # Conservative quality estimate for fallback model
        src_words = len(text.split())
        tgt_words = len(full_translation.split())
        ratio = tgt_words / max(src_words, 1)
        quality = round(min(0.85 if 0.7 <= ratio <= 1.5 else 0.65, 0.90), 4)

        return full_translation, quality
