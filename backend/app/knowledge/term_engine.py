"""
Term Explanation & Specialized Term Detection Engine — SentinelTranslate AI
=============================================================================
Identifies specialized terminology across 20 distinct domain categories:
  1. Defense Terms
  2. Military Ranks
  3. Military Operations
  4. Border Terminology
  5. Government Departments
  6. Legal Terms
  7. Historical Words
  8. Ancient Words
  9. Stone Inscriptions
 10. Dynasties
 11. Kingdom Names
 12. Religious Terms
 13. Festivals
 14. Traditional Vocabulary
 15. Administrative Divisions
 16. Districts
 17. Organizations
 18. Named Persons
 19. Weapons (general references)
 20. Security Operations

Provides a separate explanation panel with:
  Original Term → English Translation → Category → Contextual Meaning
"""

from typing import Dict, List, Optional
import re
from loguru import logger


CATEGORIES = [
    "Defense Terms",
    "Military Ranks",
    "Military Operations",
    "Border Terminology",
    "Government Departments",
    "Legal Terms",
    "Historical Words",
    "Ancient Words",
    "Stone Inscriptions",
    "Dynasties",
    "Kingdom Names",
    "Religious Terms",
    "Festivals",
    "Traditional Vocabulary",
    "Administrative Divisions",
    "Districts",
    "Organizations",
    "Named Persons",
    "Weapons (general references)",
    "Security Operations",
]

# Database of specialized terms with translation, category, and meaning
SPECIALIZED_DATABASE: List[Dict[str, str]] = [
    # ── Festivals & Traditional ──
    {
        "term": "दशैं",
        "lang": "npi_Deva",
        "translation": "Dashain",
        "category": "Festivals",
        "meaning": "Major Hindu festival celebrated in Nepal commemorating the victory of good over evil."
    },
    {
        "term": "तिहार",
        "lang": "npi_Deva",
        "translation": "Tihar",
        "category": "Festivals",
        "meaning": "Five-day Hindu festival of lights celebrated in Nepal, honoring animals and the bond between siblings."
    },
    {
        "term": "छठ",
        "lang": "npi_Deva",
        "translation": "Chhath",
        "category": "Festivals",
        "meaning": "Ancient Hindu festival dedicated to the Sun God Surya and Chhathi Maiya."
    },
    {
        "term": "වෙසක්",
        "lang": "sin_Sinh",
        "translation": "Vesak",
        "category": "Festivals",
        "meaning": "Buddhist festival commemorating the birth, enlightenment and passing of Buddha."
    },
    {
        "term": "පොසොන්",
        "lang": "sin_Sinh",
        "translation": "Poson",
        "category": "Festivals",
        "meaning": "Annual festival celebrating the arrival of Buddhism in Sri Lanka in the 3rd century BCE."
    },
    {
        "term": "ඇසළ",
        "lang": "sin_Sinh",
        "translation": "Esala",
        "category": "Festivals",
        "meaning": "Grand festival in Kandy featuring the Sacred Tooth Relic procession."
    },

    # ── Defense & Military Units ──
    {
        "term": "नेपाली सेना",
        "lang": "npi_Deva",
        "translation": "Nepal Army",
        "category": "Organizations",
        "meaning": "Official land military force of Nepal responsible for defense and national security."
    },
    {
        "term": "सशस्त्र प्रहरी",
        "lang": "npi_Deva",
        "translation": "Armed Police Force",
        "category": "Security Operations",
        "meaning": "Paramilitary force of Nepal tasked with counter-insurgency and border security."
    },
    {
        "term": "ශ්‍රී ලංකා යුද හමුදාව",
        "lang": "sin_Sinh",
        "translation": "Sri Lanka Army",
        "category": "Organizations",
        "meaning": "The primary land military service of the Democratic Socialist Republic of Sri Lanka."
    },
    {
        "term": "ගුවන් හමුදාව",
        "lang": "sin_Sinh",
        "translation": "Air Force",
        "category": "Defense Terms",
        "meaning": "Aerial warfare force component of national defense."
    },
    {
        "term": "නාවික හමුදාව",
        "lang": "sin_Sinh",
        "translation": "Navy",
        "category": "Defense Terms",
        "meaning": "Maritime military defense service branch."
    },

    # ── Military Ranks ──
    {
        "term": "प्रधान सेनापति",
        "lang": "npi_Deva",
        "translation": "Chief of Army Staff",
        "category": "Military Ranks",
        "meaning": "The highest-ranking military officer in the Nepal Army."
    },
    {
        "term": "जनरल",
        "lang": "npi_Deva",
        "translation": "General",
        "category": "Military Ranks",
        "meaning": "Four-star senior military officer rank."
    },
    {
        "term": "ब्रिगेडियर जनरल",
        "lang": "npi_Deva",
        "translation": "Brigadier General",
        "category": "Military Ranks",
        "meaning": "One-star general officer in military command."
    },
    {
        "term": "कर्नेल",
        "lang": "npi_Deva",
        "translation": "Colonel",
        "category": "Military Ranks",
        "meaning": "Senior field officer rank below Brigadier General."
    },
    {
        "term": "ජනරාල්",
        "lang": "sin_Sinh",
        "translation": "General",
        "category": "Military Ranks",
        "meaning": "Senior commander rank in military forces."
    },
    {
        "term": "කර්නල්",
        "lang": "sin_Sinh",
        "translation": "Colonel",
        "category": "Military Ranks",
        "meaning": "Field officer in command of a regiment or unit."
    },

    # ── Border & Security Operations ──
    {
        "term": "सीमा सुरक्षा",
        "lang": "npi_Deva",
        "translation": "Border Security",
        "category": "Border Terminology",
        "meaning": "Measures enforcing national territorial integrity and border controls."
    },
    {
        "term": "गस्ती",
        "lang": "npi_Deva",
        "translation": "Patrol",
        "category": "Security Operations",
        "meaning": "Tactical reconnaissance or security sweep operation."
    },
    {
        "term": "දේශ සීමාව",
        "lang": "sin_Sinh",
        "translation": "National Border",
        "category": "Border Terminology",
        "meaning": "Geographical border dividing sovereign national territories."
    },
    {
        "term": "මුරකාවල",
        "lang": "sin_Sinh",
        "translation": "Patrol / Outpost Guard",
        "category": "Security Operations",
        "meaning": "Security personnel posted to monitor and protect designated zones."
    },

    # ── Government Departments & Legal Terms ──
    {
        "term": "रक्षा मन्त्रालय",
        "lang": "npi_Deva",
        "translation": "Ministry of Defence",
        "category": "Government Departments",
        "meaning": "Executive government department responsible for national defense policy."
    },
    {
        "term": "गृह मन्त्रालय",
        "lang": "npi_Deva",
        "translation": "Ministry of Home Affairs",
        "category": "Government Departments",
        "meaning": "Government department in charge of internal security and civil governance."
    },
    {
        "term": "सर्वोच्च अदालत",
        "lang": "npi_Deva",
        "translation": "Supreme Court",
        "category": "Legal Terms",
        "meaning": "The apex judicial institution and constitutional court."
    },
    {
        "term": "ආරක්ෂක අමාත්‍යාංශය",
        "lang": "sin_Sinh",
        "translation": "Ministry of Defence",
        "category": "Government Departments",
        "meaning": "Cabinet ministry formulating defense and military strategy."
    },
    {
        "term": "ශ්‍රේෂ්ඨාධිකරණය",
        "lang": "sin_Sinh",
        "translation": "Supreme Court",
        "category": "Legal Terms",
        "meaning": "Highest judicial court of final appellate jurisdiction."
    },

    # ── Historical, Ancient & Stone Inscriptions ──
    {
        "term": "शिलालेख",
        "lang": "npi_Deva",
        "translation": "Stone Inscription",
        "category": "Stone Inscriptions",
        "meaning": "Ancient epigraphic inscription carved into stone monuments or rock pillars."
    },
    {
        "term": "मल्ल वंश",
        "lang": "npi_Deva",
        "translation": "Malla Dynasty",
        "category": "Dynasties",
        "meaning": "Ruling dynasty of Kathmandu Valley from the 12th to 18th centuries."
    },
    {
        "term": "शाह वंश",
        "lang": "npi_Deva",
        "translation": "Shah Dynasty",
        "category": "Dynasties",
        "meaning": "Ruling royal house that unified modern Nepal under King Prithvi Narayan Shah."
    },
    {
        "term": "काठमाडौं राज्य",
        "lang": "npi_Deva",
        "translation": "Kingdom of Kathmandu",
        "category": "Kingdom Names",
        "meaning": "Historic Malla realm situated in central Nepal."
    },
    {
        "term": "සෙල්ලිපිය",
        "lang": "sin_Sinh",
        "translation": "Stone Inscription",
        "category": "Stone Inscriptions",
        "meaning": "Ancient Rock or Pillar Inscription (Epigraph) detailing royal decrees or religious donations."
    },
    {
        "term": "අනුරාධපුර රාජධානිය",
        "lang": "sin_Sinh",
        "translation": "Anuradhapura Kingdom",
        "category": "Kingdom Names",
        "meaning": "First established ancient Sri Lankan kingdom (377 BCE – 1017 CE)."
    },
    {
        "term": "පොළොන්නරුව රාජධානිය",
        "lang": "sin_Sinh",
        "translation": "Polonnaruwa Kingdom",
        "category": "Kingdom Names",
        "meaning": "Major medieval royal kingdom of Sri Lanka (1055–1232 CE)."
    },
    {
        "term": "මහාවංශය",
        "lang": "sin_Sinh",
        "translation": "Mahavamsa",
        "category": "Historical Words",
        "meaning": "Pali epic poem chronicle detailing the ancient royal lineage and Buddhist history of Sri Lanka."
    },
    {
        "term": "සිංහල රාජවංශය",
        "lang": "sin_Sinh",
        "translation": "Sinhalese Dynasty",
        "category": "Dynasties",
        "meaning": "Royal lineage of ancient Sri Lankan monarchs."
    },

    # ── Administrative Divisions & Districts ──
    {
        "term": "गाउँपालिका",
        "lang": "npi_Deva",
        "translation": "Rural Municipality (Gaunpalika)",
        "category": "Administrative Divisions",
        "meaning": "Sub-district local governance unit in Nepal."
    },
    {
        "term": "नगरपालिका",
        "lang": "npi_Deva",
        "translation": "Municipality (Nagarpalika)",
        "category": "Administrative Divisions",
        "meaning": "Urban local self-government administrative authority."
    },
    {
        "term": "काठमाडौं",
        "lang": "npi_Deva",
        "translation": "Kathmandu",
        "category": "Districts",
        "meaning": "Capital district and urban metropolis of Nepal."
    },
    {
        "term": "ලංකා දිස්ත්‍රික්කය",
        "lang": "sin_Sinh",
        "translation": "District Unit",
        "category": "Administrative Divisions",
        "meaning": "Second-level administrative subdivision of Sri Lanka."
    },
    {
        "term": "කොළඹ",
        "lang": "sin_Sinh",
        "translation": "Colombo",
        "category": "Districts",
        "meaning": "Commercial capital district and coastal seaport city of Sri Lanka."
    },
    {
        "term": "මහනුවර",
        "lang": "sin_Sinh",
        "translation": "Kandy",
        "category": "Districts",
        "meaning": "Historic hill capital district in central Sri Lanka."
    },

    # ── Ancient & Religious Words ──
    {
        "term": "पशुपतिनाथ",
        "lang": "npi_Deva",
        "translation": "Pashupatinath",
        "category": "Religious Terms",
        "meaning": "Sacred Hindu temple dedicated to Lord Shiva situated along the Bagmati River."
    },
    {
        "term": "लुम्बिनी",
        "lang": "npi_Deva",
        "translation": "Lumbini",
        "category": "Ancient Words",
        "meaning": "UNESCO World Heritage site and sacred birthplace of Siddhartha Gautama (Buddha)."
    },
    {
        "term": "දළදා මාලිගාව",
        "lang": "sin_Sinh",
        "translation": "Temple of the Sacred Tooth Relic",
        "category": "Religious Terms",
        "meaning": "Sacred Buddhist shrine in Kandy housing the relic of the tooth of the Buddha."
    },
    {
        "term": "සීගිරිය",
        "lang": "sin_Sinh",
        "translation": "Sigiriya",
        "category": "Ancient Words",
        "meaning": "Ancient rock fortress and palace ruins built by King Kashyapa in the 5th century CE."
    },

    # ── Weapons & Tactical ──
    {
        "term": "खुकुरी",
        "lang": "npi_Deva",
        "translation": "Kukri",
        "category": "Weapons (general references)",
        "meaning": "Traditional curved Nepalese blade knife associated with Gurkha soldiers."
    },
    {
        "term": "हतियार",
        "lang": "npi_Deva",
        "translation": "Weapon / Armament",
        "category": "Weapons (general references)",
        "meaning": "General military armaments or defensive equipment."
    },
    {
        "term": "ආයුධ",
        "lang": "sin_Sinh",
        "translation": "Weaponry / Arms",
        "category": "Weapons (general references)",
        "meaning": "Combat equipment or armed force material."
    },

    # ── Named Persons ──
    {
        "term": "पृथ्वीनारायण शाह",
        "lang": "npi_Deva",
        "translation": "King Prithvi Narayan Shah",
        "category": "Named Persons",
        "meaning": "Founder of unified Nepal and first monarch of the House of Shah."
    },
    {
        "term": "දුටුගැමුණු රජු",
        "lang": "sin_Sinh",
        "translation": "King Dutugemunu",
        "category": "Named Persons",
        "meaning": "Ancient Sinhalese king celebrated for unifying Sri Lanka and expanding Anuradhapura."
    }
]


class TermExplanationEngine:
    """Singleton engine for specialized term detection and contextual explanation generation."""

    _instance: Optional["TermExplanationEngine"] = None

    def __init__(self) -> None:
        self._database = SPECIALIZED_DATABASE

    @classmethod
    def get_instance(cls) -> "TermExplanationEngine":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def process(self, text: str, source_lang: str) -> tuple[Dict[str, List[str]], List[Dict[str, str]]]:
        """
        Analyze text and return:
        1. specialized_terms: dict mapping category -> list of matched terms
        2. term_explanations: list of dicts with original, translation, category, meaning
        """
        specialized_terms: Dict[str, List[str]] = {cat: [] for cat in CATEGORIES}
        explanations: List[Dict[str, str]] = []
        seen_terms = set()

        if not text:
            return specialized_terms, explanations

        for entry in self._database:
            term = entry["term"]
            lang = entry["lang"]

            # Filter by language if specified, or scan verbatim
            if lang and lang != source_lang and source_lang not in ("auto", "unknown"):
                continue

            if term in text and term not in seen_terms:
                seen_terms.add(term)
                cat = entry["category"]

                if cat in specialized_terms:
                    specialized_terms[cat].append(entry["translation"])
                else:
                    specialized_terms[cat] = [entry["translation"]]

                explanations.append({
                    "original": term,
                    "translation": entry["translation"],
                    "category": cat,
                    "meaning": entry["meaning"],
                })

        # Remove empty categories for clean payload output
        cleaned_terms = {k: v for k, v in specialized_terms.items() if v}

        return cleaned_terms, explanations
