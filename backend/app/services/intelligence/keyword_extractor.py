"""
Keyword Extraction Module — SentinelTranslate AI
=================================================
Feature 3: Extracts domain terms, government keywords, military terms,
and named entities to render keyword chips.
"""

import re
from typing import Dict, Any, List


class KeywordExtractor:
    """Production keyword extraction engine for intelligence documents."""

    GOVT_KEYWORDS = [
        "ministry", "department", "gazette", "government", "official", "council",
        "parliament", "commission", "bureau", "authority", "secretary", "nepal", "sri lanka"
    ]

    MILITARY_KEYWORDS = [
        "army", "defense", "headquarters", "regiment", "battalion", "security",
        "operation", "commander", "general", "colonel", "patrol", "reconnaissance", "intelligence"
    ]

    @staticmethod
    def extract_keywords(text: str, entities: List[Dict[str, Any]] = None) -> Dict[str, List[str]]:
        """
        Extract categorized keywords and entity chips.
        Returns dict of categorized keyword lists.
        """
        if not text:
            return {
                "important_words": [],
                "government_terms": [],
                "military_terms": [],
                "people": [],
                "locations": [],
                "dates": [],
                "organizations": [],
            }

        text_lower = text.lower()

        # Govt & Military keywords
        govt_found = [kw for kw in KeywordExtractor.GOVT_KEYWORDS if kw in text_lower]
        military_found = [kw for kw in KeywordExtractor.MILITARY_KEYWORDS if kw in text_lower]

        # Extract entities by category if passed
        people, locations, dates, orgs = [], [], [], []
        if entities:
            for ent in entities:
                ent_type = str(ent.get("entity_type", "")).upper()
                text_val = ent.get("text", "")
                if not text_val:
                    continue
                if "PERSON" in ent_type and text_val not in people:
                    people.append(text_val)
                elif ("LOC" in ent_type or "GPE" in ent_type) and text_val not in locations:
                    locations.append(text_val)
                elif "DATE" in ent_type and text_val not in dates:
                    dates.append(text_val)
                elif "ORG" in ent_type and text_val not in orgs:
                    orgs.append(text_val)

        # Important words (frequent capitalized or significant words)
        words = re.findall(r'\b[A-Z][a-z]{3,}\b', text)
        important = list(dict.fromkeys([w for w in words if w.lower() not in govt_found and w.lower() not in military_found]))[:10]

        return {
            "important_words": important[:10],
            "government_terms": [g.title() for g in set(govt_found)],
            "military_terms": [m.title() for m in set(military_found)],
            "people": people[:10],
            "locations": locations[:10],
            "dates": dates[:10],
            "organizations": orgs[:10],
        }
