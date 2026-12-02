"""
Document Classifier Module — SentinelTranslate AI
==================================================
Model 11: Automatic Document Category Classifier
Classifies text into categories:
- Passport
- Government Notice
- Military Report
- Legal Document
- Educational Certificate
- Historical Record
- Immigration Form
- Visa
- Research Paper

Returns category classification label + confidence score.
"""

import re
from typing import Dict, Any
from loguru import logger


class DocumentClassifier:
    """Production rule-and-keyword based classifier for intelligence documents."""

    CATEGORIES = {
        "Passport": [
            r"passport", r"राहदानी", r"පස්පෝට්", r"republic of", r"date of birth",
            r"nationality", r"place of birth", r"expiry date", r"surname", r"given name"
        ],
        "Government Notice": [
            r"government of", r"ministry of", r"gazette", r"नेपाल सरकार", r"मंत्रालय",
            r"ශ්‍රී ලංකා ප්‍රජාතාන්ත්‍රික", r"circular", r"official notice", r"department"
        ],
        "Military Report": [
            r"military", r"defense", r"army", r"headquarters", r"सेना", r"जंगी अड्डा",
            r"හමුදාව", r"operation", r"regiment", r"security assessment", r"intel"
        ],
        "Legal Document": [
            r"court", r"verdict", r"judge", r"adjudication", r"अदालत", r"न्यायालय",
            r"උසාවිය", r"statute", r"affidavit", r"plaintiff", r"defendant", r"section \d+"
        ],
        "Educational Certificate": [
            r"university", r"certificate", r"degree", r"transcript", r"विश्वविद्यालय",
            r"විශ්වවිද්‍යාලය", r"examination", r"passed", r"bachelor", r"master", r"school"
        ],
        "Historical Record": [
            r"dynasty", r"ancient", r"king", r"royal", r"इतिहास", r"ऐतिहासिक",
            r"ඉතිහාසය", r"treaty", r"archaeological", r"manuscript", r"century"
        ],
        "Immigration Form": [
            r"immigration", r"entry permit", r"arrival card", r"customs", r"अध्यागमन",
            r"ආගමන", r"port of entry", r"duration of stay", r"foreign national"
        ],
        "Visa": [
            r"visa", r"entry visa", r"tourist visa", r"valid for", r"वीसा", r"වීසා",
            r"single entry", r"multiple entry", r"consular"
        ],
        "Research Paper": [
            r"abstract", r"introduction", r"methodology", r"conclusion", r"references",
            r"journal of", r"doi:", r"proceedings", r"analysis", r"study"
        ],
    }

    @staticmethod
    def classify(text: str) -> Dict[str, Any]:
        """
        Classify input document text into intelligence category.
        Returns {"category": str, "confidence": float}.
        """
        if not text or len(text.strip()) < 10:
            return {"category": "Government Notice", "confidence": 0.50}

        text_lower = text.lower()
        scores: Dict[str, int] = {cat: 0 for cat in DocumentClassifier.CATEGORIES}

        for cat, keywords in DocumentClassifier.CATEGORIES.items():
            for kw in keywords:
                matches = len(re.findall(kw, text_lower))
                scores[cat] += matches

        best_category = max(scores, key=scores.get)
        max_score = scores[best_category]

        if max_score == 0:
            return {"category": "Government Notice", "confidence": 0.50}

        # Calculate confidence score
        total_score = sum(scores.values())
        confidence = round(min(0.98, 0.55 + (max_score / max(total_score, 1)) * 0.43), 2)

        return {
            "category": best_category,
            "confidence": confidence,
        }
