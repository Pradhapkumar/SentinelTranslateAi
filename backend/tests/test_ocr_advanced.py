"""
Unit tests for OCR Preprocessing & Error Correction — SentinelTranslate AI
"""

import numpy as np
import cv2
from app.ocr.preprocessor import OCRPreprocessor
from app.ocr.error_correction import OCRErrorCorrector


def test_ocr_preprocessor_pipeline():
    # Create a synthetic image (100x100 white square with black text box)
    img = np.ones((500, 500, 3), dtype=np.uint8) * 255
    cv2.putText(img, "TEST OCR", (50, 250), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 3)

    _, encoded = cv2.imencode(".png", img)
    raw_bytes = encoded.tobytes()

    processed_bytes = OCRPreprocessor.preprocess_image(raw_bytes, force=True)
    assert isinstance(processed_bytes, bytes)
    assert len(processed_bytes) > 0


def test_ocr_preprocessor_skip_confidence():
    dummy_bytes = b"fake_image_bytes"
    res = OCRPreprocessor.preprocess_image(dummy_bytes, skip_if_confidence=0.98)
    assert res == dummy_bytes


def test_ocr_error_correction():
    raw_text = "नेपाल  सरकार ।।  100%"
    corrected = OCRErrorCorrector.correct(raw_text)
    assert "  " not in corrected
    assert "॥" in corrected
