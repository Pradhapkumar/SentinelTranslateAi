"""
Cultural Context Engine — SentinelTranslate AI
===============================================
Recognizes Nepali and Sinhala cultural entities: festivals, government bodies,
historical places, religious sites, ethnic groups.
Returns explanatory notes that enrich the translation output.
"""

from typing import Optional

from loguru import logger


# ── Cultural Knowledge Base ─────────────────────────────────────────────────

NEPALI_CULTURAL_ENTITIES = {
    # Festivals
    "दशैं": {
        "english": "Dashain",
        "category": "festival",
        "explanation": (
            "Dashain is the most important and widely celebrated festival in Nepal. "
            "It is a 15-day Hindu festival commemorating the victory of goddess Durga "
            "over the demon Mahishasur, observed in autumn (October)."
        ),
    },
    "तिहार": {
        "english": "Tihar",
        "category": "festival",
        "explanation": (
            "Tihar (also called Deepawali) is Nepal's festival of lights, celebrated "
            "for 5 days, honoring crows, dogs, cows, oxen, and brothers."
        ),
    },
    "होली": {
        "english": "Holi",
        "category": "festival",
        "explanation": "Holi is the Hindu festival of colors, celebrating the arrival of spring.",
    },
    "इन्द्र जात्रा": {
        "english": "Indra Jatra",
        "category": "festival",
        "explanation": (
            "Indra Jatra is a major festival in Kathmandu celebrating the rain god Indra, "
            "featuring the chariot procession of the Living Goddess Kumari."
        ),
    },
    # Government bodies
    "नेपाल सरकार": {
        "english": "Government of Nepal",
        "category": "government",
        "explanation": "The central government of the Federal Democratic Republic of Nepal.",
    },
    "राष्ट्रिय योजना आयोग": {
        "english": "National Planning Commission",
        "category": "government",
        "explanation": "Nepal's apex body for national planning and development policy.",
    },
    # Historical places
    "पशुपतिनाथ": {
        "english": "Pashupatinath Temple",
        "category": "heritage_site",
        "explanation": (
            "Pashupatinath is a famous Hindu temple complex on the banks of the Bagmati River "
            "in Kathmandu, Nepal. It is a UNESCO World Heritage Site and one of the most "
            "sacred temples of Shiva in the world."
        ),
    },
    "सगरमाथा": {
        "english": "Mount Everest",
        "category": "geographical",
        "explanation": (
            "Sagarmatha (Mount Everest) is the world's highest mountain at 8,848.86m, "
            "located in the Nepali Himalayas. Called 'Chomolungma' in Tibetan."
        ),
    },
    "लुम्बिनी": {
        "english": "Lumbini",
        "category": "heritage_site",
        "explanation": (
            "Lumbini is the birthplace of Siddhartha Gautama (the Buddha), "
            "located in southwestern Nepal. It is a UNESCO World Heritage Site and "
            "a major pilgrimage site for Buddhists worldwide."
        ),
    },
    "बौद्धनाथ": {
        "english": "Boudhanath Stupa",
        "category": "heritage_site",
        "explanation": (
            "Boudhanath is one of the largest spherical stupas in Nepal and the world, "
            "a center of Tibetan Buddhism in Kathmandu. UNESCO World Heritage Site."
        ),
    },
}

SINHALA_CULTURAL_ENTITIES = {
    # Festivals
    "වෙසක්": {
        "english": "Vesak",
        "category": "festival",
        "explanation": (
            "Vesak (also Wesak) is the most sacred Buddhist festival, marking the birth, "
            "enlightenment, and parinirvana (death) of Gautama Buddha. Celebrated on the "
            "full moon of May. A national holiday in Sri Lanka."
        ),
    },
    "පොසොන්": {
        "english": "Poson",
        "category": "festival",
        "explanation": (
            "Poson Poya is a major Buddhist festival in Sri Lanka marking the introduction "
            "of Buddhism to the island by Arahath Mahinda, son of Emperor Asoka, in 247 BCE. "
            "Celebrations center around Anuradhapura and Mihintale."
        ),
    },
    "ඇවරුදු": {
        "english": "Sinhala and Tamil New Year",
        "category": "festival",
        "explanation": (
            "Sinhala and Tamil New Year (Avurudu) is celebrated on April 13-14, "
            "marking the end of the harvest season. A national holiday observed by "
            "both Sinhalese and Tamil communities."
        ),
    },
    # Heritage
    "සීගිරිය": {
        "english": "Sigiriya (Lion Rock)",
        "category": "heritage_site",
        "explanation": (
            "Sigiriya is a UNESCO World Heritage Site in Sri Lanka — an ancient rock fortress "
            "and palace built by King Kashyapa I in the 5th century CE. Known for its "
            "extraordinary frescoes and water gardens."
        ),
    },
    "දළදා මාළිගාව": {
        "english": "Temple of the Sacred Tooth Relic",
        "category": "heritage_site",
        "explanation": (
            "The Temple of the Sacred Tooth Relic (Sri Dalada Maligawa) in Kandy, Sri Lanka "
            "houses the relic of the tooth of the Buddha. It is the most sacred place of "
            "worship in the country and a UNESCO World Heritage Site."
        ),
    },
    "ඇනුරාධාපුරය": {
        "english": "Anuradhapura",
        "category": "heritage_site",
        "explanation": (
            "Anuradhapura is a UNESCO World Heritage Site in Sri Lanka — the first "
            "ancient capital and center of Theravada Buddhism for thousands of years. "
            "Home to the sacred Bodhi tree."
        ),
    },
    # Government
    "ශ්‍රී ලංකා රජය": {
        "english": "Government of Sri Lanka",
        "category": "government",
        "explanation": "The central government of the Democratic Socialist Republic of Sri Lanka.",
    },
}


class CulturalContextEngine:
    """Singleton cultural context recognition engine."""

    _instance: Optional["CulturalContextEngine"] = None

    def __init__(self) -> None:
        logger.debug("Cultural context engine initialized")

    @classmethod
    def get_instance(cls) -> "CulturalContextEngine":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def get_cultural_notes(self, text: str, source_lang: str) -> list[dict]:
        """
        Scan text for known cultural entities and return explanations.
        Returns a list of note objects (no text modification).
        """
        notes: list[dict] = []

        if source_lang == "npi_Deva":
            entity_db = NEPALI_CULTURAL_ENTITIES
        elif source_lang == "sin_Sinh":
            entity_db = SINHALA_CULTURAL_ENTITIES
        else:
            return notes

        for term, info in entity_db.items():
            if term in text:
                notes.append({
                    "detected_term": term,
                    "english_name": info["english"],
                    "category": info["category"],
                    "explanation": info["explanation"],
                })
                logger.debug(f"Cultural entity detected: {info['english']} ({info['category']})")

        return notes

    @property
    def supported_languages(self) -> list[str]:
        return ["npi_Deva", "sin_Sinh"]
