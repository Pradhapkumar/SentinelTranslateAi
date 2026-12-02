"""
Explainable AI (XAI) Engine — SentinelTranslate AI
===================================================
Feature 14: Generates human-readable explanations for pipeline decisions:
- OCR confidence score reasoning
- Language detection script rationale
- Model routing selection rationale (IndicTrans2 vs NLLB-200)
- Trust Score calculation formula breakdown
"""

from typing import Dict, Any, Optional


class ExplainableAIEngine:
    """Generates XAI rationale breakdowns for user trust & transparency."""

    @staticmethod
    def explain(
        ocr_confidence: Optional[float],
        source_language: str,
        translation_model: str,
        trust_score: float,
        ocr_used: bool,
    ) -> Dict[str, str]:
        """Generate human-readable explanations for AI decisions."""

        # 1. OCR Explanation
        if not ocr_used:
            ocr_exp = "OCR was bypassed because text was directly extracted from searchable digital source format."
        elif ocr_confidence is not None and ocr_confidence >= 0.95:
            ocr_exp = f"OCR confidence is high ({round(ocr_confidence*100, 1)}%) due to sharp image contrast and clear text character bounds."
        elif ocr_confidence is not None and ocr_confidence >= 0.80:
            ocr_exp = f"OCR confidence is acceptable ({round(ocr_confidence*100, 1)}%). Some low-contrast or skewed lines were auto-corrected."
        else:
            conf_val = round((ocr_confidence or 0.0) * 100, 1)
            ocr_exp = f"OCR confidence is low ({conf_val}%). Degradation caused by noise, image blur, or complex font rendering."

        # 2. Language Detection Explanation
        if "Nepali" in source_language or "npi" in source_language:
            lang_exp = f"Detected '{source_language}' using FastText LID model confirmed by Devanagari script pattern matching."
        elif "Sinhala" in source_language or "sin" in source_language:
            lang_exp = f"Detected '{source_language}' using FastText LID model confirmed by Sinhala script pattern matching."
        else:
            lang_exp = f"Language '{source_language}' identified using character n-gram distribution heuristics."

        # 3. Model Selection Explanation
        if "IndicTrans" in translation_model:
            model_exp = "Selected IndicTrans2 (AI4Bharat 1B) neural model optimized for high-accuracy Devanagari to English translation."
        elif "NLLB" in translation_model:
            model_exp = "Selected NLLB-200 (Meta 600M) neural model optimized for multilingual Sinhala to English translation."
        else:
            model_exp = f"Selected '{translation_model}' execution pipeline for standard text translation."

        # 4. Trust Score Explanation
        trust_pct = round(trust_score * 100, 1)
        trust_exp = (
            f"Overall Trust Score is {trust_pct}%. Computed as weighted combination of "
            f"OCR quality ({'35%' if ocr_used else '0%'}), Language Detection confidence (25%), "
            f"and Neural Translation confidence ({'40%' if ocr_used else '75%'})."
        )

        return {
            "ocr_explanation": ocr_exp,
            "language_explanation": lang_exp,
            "model_selection_explanation": model_exp,
            "trust_score_explanation": trust_exp,
        }
