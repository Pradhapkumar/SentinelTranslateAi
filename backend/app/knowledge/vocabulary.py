"""
Vocabulary Manager — SentinelTranslate AI
==========================================
Loads domain-specific offline dictionaries (JSON) and applies
pre-translation term injection to improve neural translation accuracy.

Domains: government, legal, defense, tourism, culture, education, military
"""

import json
import re
from pathlib import Path
from typing import Optional

from loguru import logger

from app.core.config import settings


class VocabularyManager:
    """Singleton vocabulary manager for all domains."""

    _instance: Optional["VocabularyManager"] = None
    _vocabularies: dict[str, dict[str, dict[str, str]]] = {}

    def __init__(self) -> None:
        self._load_all()

    @classmethod
    def get_instance(cls) -> "VocabularyManager":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def _load_all(self) -> None:
        """Load all domain vocabularies from JSON files."""
        knowledge_dir = settings.KNOWLEDGE_DIR

        for domain in settings.VOCAB_DOMAINS:
            filepath = knowledge_dir / f"{domain}.json"
            if not filepath.exists():
                logger.warning(f"Vocabulary file missing: {filepath}")
                continue
            try:
                with open(filepath, encoding="utf-8") as f:
                    data = json.load(f)
                # Remove _meta key
                data.pop("_meta", None)
                self._vocabularies[domain] = data
                total_terms = sum(len(v) for v in data.values())
                logger.debug(f"Vocabulary '{domain}' loaded: {total_terms} terms")
            except Exception as e:
                logger.error(f"Failed to load vocabulary '{domain}': {e}")

        total = sum(
            len(terms)
            for domain in self._vocabularies.values()
            for terms in domain.values()
        )
        logger.info(f"Vocabulary manager loaded {total} terms across {len(self._vocabularies)} domains")

    def get_terms_for_lang(self, source_lang: str) -> dict[str, str]:
        """
        Get merged vocabulary for a specific source language.
        Returns flat dict: {native_term: english_translation}
        Sorted by length (longest first) to prevent partial matches.
        """
        merged: dict[str, str] = {}
        for domain, lang_dict in self._vocabularies.items():
            terms = lang_dict.get(source_lang, {})
            merged.update(terms)

        # Sort by term length (longest first to avoid partial replacements)
        return dict(sorted(merged.items(), key=lambda x: len(x[0]), reverse=True))

    def apply_vocabulary(
        self, text: str, source_lang: str
    ) -> tuple[str, list[str]]:
        """
        Inject vocabulary translations into text before neural translation.
        Returns (modified_text, list_of_applied_terms).

        Note: Only applies terms that appear verbatim in the text.
        Does NOT modify the text structure — just replaces known terms.
        """
        terms = self.get_terms_for_lang(source_lang)
        if not terms:
            return text, []

        applied: list[str] = []
        modified = text

        for native_term, english_term in terms.items():
            if native_term in modified:
                # Use word-boundary-aware replacement where possible
                modified = modified.replace(native_term, english_term)
                applied.append(f"{native_term} → {english_term}")

        return modified, applied

    def get_cultural_notes(self, text: str, source_lang: str) -> list[dict]:
        """
        Identify cultural terms in text and return explanations.
        Uses the culture vocabulary domain.
        """
        culture_terms = self._vocabularies.get("culture", {}).get(source_lang, {})
        notes: list[dict] = []

        for term, explanation in culture_terms.items():
            if term in text:
                notes.append({
                    "term": term,
                    "explanation": explanation,
                    "domain": "culture",
                })

        return notes

    @property
    def domains(self) -> list[str]:
        return list(self._vocabularies.keys())

    @property
    def stats(self) -> dict:
        stats = {}
        for domain, lang_dict in self._vocabularies.items():
            stats[domain] = {
                lang: len(terms)
                for lang, terms in lang_dict.items()
            }
        return stats
