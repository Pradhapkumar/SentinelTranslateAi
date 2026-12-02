"""
OCR Image Preprocessing Module — SentinelTranslate AI
======================================================
Preprocesses input document images before OCR to maximize accuracy:
- Grayscale conversion
- CLAHE (Contrast Limited Adaptive Histogram Equalization)
- Adaptive Thresholding
- Deskew (Rotation correction)
- Noise Removal (Denoising)
- Image Resizing (Scaling low-res images)
- Sharpening
- Auto Contrast adjustment

Bypasses preprocessing automatically if prior OCR confidence > 95%.
"""

import math
import numpy as np
import cv2
from PIL import Image, ImageEnhance, ImageOps
from loguru import logger


class OCRPreprocessor:
    """Production-grade image preprocessor for multilingual document OCR."""

    @staticmethod
    def preprocess_image(
        image_bytes: bytes,
        skip_if_confidence: float = None,
        force: bool = False,
    ) -> bytes:
        """
        Full image preprocessing pipeline.
        Returns preprocessed image as PNG bytes.
        """
        if skip_if_confidence is not None and skip_if_confidence > 0.95 and not force:
            logger.info("OCR confidence > 95% — skipping preprocessing")
            return image_bytes

        try:
            # Decode image bytes to OpenCV matrix
            nparr = np.frombuffer(image_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            if img is None:
                logger.warning("Could not decode image bytes for preprocessing — returning raw bytes")
                return image_bytes

            # 1. Grayscale
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            # 2. Resize if small
            h, w = gray.shape[:2]
            if w < 1000 or h < 1000:
                scale = max(1000 / w, 1000 / h)
                gray = cv2.resize(gray, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_CUBIC)

            # 3. Deskew
            gray = OCRPreprocessor.deskew(gray)

            # 4. Noise Removal
            denoised = cv2.fastNlMeansDenoising(gray, h=10, templateWindowSize=7, searchWindowSize=21)

            # 5. CLAHE (Adaptive Histogram Equalization)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            contrast_enhanced = clahe.apply(denoised)

            # 6. Sharpening
            sharpen_kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)
            sharpened = cv2.filter2D(contrast_enhanced, -1, sharpen_kernel)

            # 7. Adaptive Threshold
            binary = cv2.adaptiveThreshold(
                sharpened, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
            )

            # Encode back to PNG bytes
            success, encoded_img = cv2.imencode(".png", binary)
            if success:
                return encoded_img.tobytes()

            return image_bytes

        except Exception as e:
            logger.warning(f"Error during OCR image preprocessing: {e} — falling back to raw image")
            return image_bytes

    @staticmethod
    def deskew(image: np.ndarray) -> np.ndarray:
        """Detect document skew angle and rotate image to straighten text lines."""
        try:
            # Detect edges
            edges = cv2.Canny(image, 50, 200, apertureSize=3)
            lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=100, minLineLength=100, maxLineGap=10)

            if lines is None:
                return image

            angles = []
            for line in lines:
                x1, y1, x2, y2 = line[0]
                angle = math.degrees(math.atan2(y2 - y1, x2 - x1))
                if -45 < angle < 45:
                    angles.append(angle)

            if not angles:
                return image

            median_angle = float(np.median(angles))
            if abs(median_angle) < 0.5:  # Ignore trivial skew
                return image

            (h, w) = image.shape[:2]
            center = (w // 2, h // 2)
            M = cv2.getRotationMatrix2D(center, median_angle, 1.0)
            rotated = cv2.warpAffine(
                image, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE
            )
            return rotated

        except Exception as e:
            logger.warning(f"Deskew failed: {e}")
            return image
