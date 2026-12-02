"""
Document Summarization Module — SentinelTranslate AI
=====================================================
Feature 2: Generates structured English summaries:
- Short Summary (1-2 sentences)
- Detailed Summary
- Key Points (max 10 bullet points)
"""

import re
from typing import Dict, Any, List
from loguru import logger


class DocumentSummarizer:
    """Production summarization engine for translated documents."""

    @staticmethod
    def summarize(text: str) -> Dict[str, Any]:
        """
        Generate short summary, detailed summary, and key points from English text.
        Returns {"short_summary": str, "detailed_summary": str, "key_points": List[str]}.
        """
        if not text or len(text.strip()) < 10:
            return {
                "short_summary": "Empty or minimal document content.",
                "detailed_summary": "The document contains insufficient text to generate a full summary.",
                "key_points": ["Document contains minimal text."],
            }

        # Split into sentences
        sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]

        if not sentences:
            sentences = [text.strip()]

        # Short summary: First 1-2 sentences
        short_summary = " ".join(sentences[:2])

        # Detailed summary: Up to first 4 sentences or paragraph snippet
        detailed_summary = " ".join(sentences[:5])

        # Key points: Extract representative sentences (max 10)
        key_points: List[str] = []
        for s in sentences:
            if len(key_points) >= 10:
                break
            # Ignore trivial short fragments
            if len(s) > 15 and s not in key_points:
                key_points.append(s)

        if not key_points:
            key_points = [short_summary]

        return {
            "short_summary": short_summary,
            "detailed_summary": detailed_summary,
            "key_points": key_points[:10],
        }
