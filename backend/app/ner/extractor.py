"""
NER Extractor — SentinelTranslate AI
======================================
Named Entity Recognition using spaCy (en_core_web_sm) on translated English text.
Augmented with custom regex patterns for:
  - Passport numbers (various formats)
  - Government ID numbers
  - Phone numbers (Nepali / Sri Lankan formats)
  - Email addresses
"""

import re
from typing import Optional

from loguru import logger

from app.schemas.ner import NEREntity, NERResult, EntityType


# ── Custom Regex Patterns ──────────────────────────────────────────────────

CUSTOM_PATTERNS: list[tuple[str, EntityType, str]] = [
    # Passport — generic alphanumeric patterns
    (
        r"\b[A-Z]{1,2}[0-9]{6,8}\b",
        EntityType.PASSPORT,
        "Passport Number",
    ),
    # Nepal National ID — 10+ digit number
    (
        r"\b\d{10,12}\b",
        EntityType.GOVT_ID,
        "National ID / Registration Number",
    ),
    # Phone — Nepal (+977-) and Sri Lanka (+94-)
    (
        r"\+977[-\s]?\d{2}[-\s]?\d{7,8}",
        EntityType.PHONE,
        "Nepal Phone Number",
    ),
    (
        r"\+94[-\s]?\d{2}[-\s]?\d{7}",
        EntityType.PHONE,
        "Sri Lanka Phone Number",
    ),
    (
        r"\b0[0-9]{9,10}\b",
        EntityType.PHONE,
        "Phone Number",
    ),
    # Email
    (
        r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b",
        EntityType.EMAIL,
        "Email Address",
    ),
    # Date patterns
    (
        r"\b\d{1,2}[/\-\.]\d{1,2}[/\-\.]\d{2,4}\b",
        EntityType.DATE,
        "Date",
    ),
    # Government registration numbers
    (
        r"\bReg\.?\s*No\.?\s*\d+\b",
        EntityType.GOVT_ID,
        "Registration Number",
    ),
    (
        r"\bCase\s+No\.?\s*\d+\b",
        EntityType.GOVT_ID,
        "Case Number",
    ),
    # Military Units
    (
        r"\b(?:Nepal Army|Sri Lanka Army|Armed Police Force|Air Force|Navy|Battalion|Brigade|Division|Regiment)\b",
        EntityType.MILITARY_UNIT,
        "Military Unit / Force",
    ),
]


# spaCy → EntityType mapping
SPACY_LABEL_MAP: dict[str, EntityType] = {
    "PERSON": EntityType.PERSON,
    "ORG": EntityType.ORG,
    "GPE": EntityType.GPE,
    "LOC": EntityType.GPE,
    "DATE": EntityType.DATE,
    "TIME": EntityType.TIME,
    "MONEY": EntityType.OTHER,
    "PERCENT": EntityType.OTHER,
    "NORP": EntityType.ORG,
    "FAC": EntityType.GPE,
    "EVENT": EntityType.OTHER,
    "WORK_OF_ART": EntityType.OTHER,
    "CARDINAL": EntityType.OTHER,
}


class NERExtractor:
    """Singleton NER engine combining spaCy with custom regex."""

    _instance: Optional["NERExtractor"] = None
    _nlp = None
    _loaded: bool = False

    def __init__(self) -> None:
        self._load()

    @classmethod
    def get_instance(cls) -> "NERExtractor":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def _load(self) -> None:
        """Load spaCy model."""
        try:
            import spacy  # type: ignore
            from app.core.config import settings

            self._nlp = spacy.load(settings.SPACY_MODEL)
            self._loaded = True
            logger.info(f"spaCy model '{settings.SPACY_MODEL}' loaded ✓")
        except OSError:
            logger.warning(
                "spaCy model 'en_core_web_sm' not found. "
                "Run: python -m spacy download en_core_web_sm"
            )
            self._loaded = False
        except ImportError:
            logger.warning("spaCy not installed. NER will use regex-only mode.")
            self._loaded = False

    def _run_spacy(self, text: str) -> list[NEREntity]:
        """Run spaCy NER on English text."""
        entities: list[NEREntity] = []
        if not self._loaded or self._nlp is None:
            return entities

        doc = self._nlp(text)
        seen_spans: set[tuple[int, int]] = set()

        for i, ent in enumerate(doc.ents):
            entity_type = SPACY_LABEL_MAP.get(ent.label_, EntityType.OTHER)
            span_key = (ent.start_char, ent.end_char)
            if span_key in seen_spans:
                continue
            seen_spans.add(span_key)

            entities.append(NEREntity(
                id=i + 1,
                text=ent.text,
                entity_type=entity_type,
                label=ent.label_,
                start=ent.start_char,
                end=ent.end_char,
                confidence=0.85,  # spaCy doesn't provide token-level confidence
                source="spacy",
            ))

        return entities

    def _run_regex(self, text: str, offset: int = 0) -> list[NEREntity]:
        """Run custom regex patterns for domain-specific entities."""
        entities: list[NEREntity] = []

        for pattern, entity_type, label in CUSTOM_PATTERNS:
            for match in re.finditer(pattern, text):
                entities.append(NEREntity(
                    id=0,  # Will be renumbered
                    text=match.group(),
                    entity_type=entity_type,
                    label=label,
                    start=match.start() + offset,
                    end=match.end() + offset,
                    confidence=0.92,
                    source="regex",
                ))

        return entities

    def _deduplicate(self, entities: list[NEREntity]) -> list[NEREntity]:
        """Remove duplicate/overlapping entities (prefer regex over spaCy for IDs)."""
        if not entities:
            return []

        # Sort by start position
        sorted_ents = sorted(entities, key=lambda e: (e.start, -e.confidence))
        deduped: list[NEREntity] = []
        last_end = -1

        for ent in sorted_ents:
            if ent.start >= last_end:
                deduped.append(ent)
                last_end = ent.end

        # Re-number
        for i, ent in enumerate(deduped):
            ent.id = i + 1

        return deduped

    def extract(self, text: str) -> NERResult:
        """
        Extract named entities from English translated text.
        Combines spaCy + custom regex, deduplicates, returns NERResult.
        """
        if not text.strip():
            return NERResult(entities=[], entity_count=0, text_length=0)

        spacy_entities = self._run_spacy(text)
        regex_entities = self._run_regex(text)

        # Combine — regex gets priority for IDs/phones/emails
        all_entities = regex_entities + [
            e for e in spacy_entities
            if e.entity_type not in {
                EntityType.PASSPORT, EntityType.GOVT_ID,
                EntityType.PHONE, EntityType.EMAIL,
            }
        ]

        final_entities = self._deduplicate(all_entities)

        return NERResult(
            entities=final_entities,
            entity_count=len(final_entities),
            text_length=len(text),
        )
