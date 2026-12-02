"""
Quality Estimation Service — SentinelTranslate AI
===================================================
Computes trust scores from multiple quality signals:
  - OCR quality (average confidence)
  - Language detection confidence
  - Translation quality (model heuristic)
  - Overall trust score (weighted average)
"""

from app.core.config import settings


class QualityService:
    """Compute and report document processing quality scores."""

    @staticmethod
    def compute_trust_score(
        ocr_confidence: float | None,
        lang_confidence: float,
        translation_quality: float,
    ) -> float:
        """
        Weighted trust score from OCR, language detection, and translation quality.

        Weights (configurable via settings):
          OCR:         35%
          Language:    25%
          Translation: 40%

        If OCR was not used (direct text), OCR weight is redistributed to translation.
        """
        w_ocr = settings.TRUST_SCORE_OCR_WEIGHT
        w_lang = settings.TRUST_SCORE_LANG_WEIGHT
        w_trans = settings.TRUST_SCORE_TRANS_WEIGHT

        if ocr_confidence is None:
            # No OCR — distribute OCR weight to translation
            w_trans += w_ocr
            w_ocr = 0.0

        score = (
            (ocr_confidence or 0.0) * w_ocr
            + lang_confidence * w_lang
            + translation_quality * w_trans
        )

        return round(min(score, 0.999), 4)

    @staticmethod
    def compute_ocr_quality(avg_confidence: float) -> float:
        """
        Map raw OCR confidence to a quality score.
        Adds penalty for borderline confidence.
        """
        if avg_confidence >= 0.95:
            return avg_confidence
        elif avg_confidence >= 0.90:
            return avg_confidence * 0.98
        elif avg_confidence >= 0.80:
            return avg_confidence * 0.95
        else:
            return avg_confidence * 0.85

    @staticmethod
    def to_percent(score: float) -> float:
        """Convert [0, 1] score to percentage string value."""
        return round(score * 100, 2)

    @staticmethod
    def quality_label(score: float) -> str:
        """Return human-readable quality label."""
        if score >= 0.90:
            return "Excellent"
        elif score >= 0.80:
            return "Good"
        elif score >= 0.70:
            return "Acceptable"
        elif score >= 0.60:
            return "Low"
        else:
            return "Poor"


# Alias for backward compatibility & Model 12 interface
QualityEstimator = QualityService
