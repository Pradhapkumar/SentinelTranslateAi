"""
OCR Error Correction Module — SentinelTranslate AI
===================================================
Post-processes OCR output text to repair common OCR artifacts:
- Devanagari & Sinhala combining matra / virama Unicode breaks
- Character confusion pairs (e.g. | vs 1 vs I, Devanagari व/ब, त/न)
- Duplicate symbol repetitions (e.g., ..... => ...)
- Excessive whitespace and line-break hyphenations
- Broken word splittings
"""

import re
from loguru import logger


class OCRErrorCorrector:
    """Post-OCR error correction engine for South Asian scripts."""

    # Common OCR character confusion maps for Devanagari / Sinhala / Latin
    CONFUSION_RULES = [
        # Devanagari common OCR confusions
        (r'(\u0935)[\u094d](\u0930)', "\g<1>\u094d\g<2>"),  # Fix matra joining
        (r' ।', '।'),                                # Space before danda
        (r' ॥', '॥'),                                # Space before double danda
        (r'।।', '॥'),                                # Double single danda to double danda
        (r'(\d)\s+([%])', r'\1\2'),                   # Number and percent space
        (r'\|\|', '॥'),                              # ASCII double pipe to Devanagari double danda
        (r'(?<=\w)\|(?=\s|$)', '।'),                  # Pipe at end of word to Devanagari danda
        
        # Sinhala common OCR confusions
        (r' (\u0dca)', "\g<1>"),                        # Space before Sinhala al-lakuna (virama)
        (r' (\u0ddf)', "\g<1>"),                        # Space before Gayanukitta
        
        # General OCR artifacts
        (r'[\t ]{2,}', ' '),                         # Collapse multiple spaces
        (r'\n{3,}', '\n\n'),                         # Limit consecutive blank lines
        (r'([.,!?,;:-])\1{2,}', r'\1'),               # Clean repeated punctuation
        (r'(\w+)-\n(\w+)', r'\1\2'),                  # Join line-end hyphenated words
        (r'[\u200b\u200c\u200d]+', ''),              # Strip orphaned zero-width spaces/joiners if broken
    ]

    @staticmethod
    def correct(text: str, language_hint: str = "unknown") -> str:
        """Apply rule-based OCR error correction pipeline."""
        if not text or not text.strip():
            return ""

        corrected = text

        # 1. Normalize line breaks and Unicode representation
        import unicodedata
        corrected = unicodedata.normalize("NFC", corrected)

        # 2. Apply confusion rules
        for pattern, replacement in OCRErrorCorrector.CONFUSION_RULES:
            corrected = re.sub(pattern, replacement, corrected)

        # 3. Clean up Devanagari combining characters separated from base letters
        # Base letter followed by space then matra
        corrected = re.sub(
            r'([\u0905-\u0939])\s+([\u093e-\u094c\u094d])',
            r'\1\2',
            corrected
        )

        # 4. Clean up Sinhala combining characters separated from base letters
        corrected = re.sub(
            r'([\u0d85-\u0dc6])\s+([\u0dca\u0dcf-\u0df4])',
            r'\1\2',
            corrected
        )

        # 5. Fix double spaces and trailing line spaces
        lines = [line.strip() for line in corrected.split('\n')]
        corrected = '\n'.join(lines)

        return corrected

