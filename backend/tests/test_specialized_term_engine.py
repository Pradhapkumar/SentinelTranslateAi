"""
Test Suite — Specialized Term Detection & Term Explanation Engine
===================================================================
Verifies 20-category specialized term detection and term explanations
for Nepali and Sinhala defense, historical, ancient, stone inscription,
and religious vocabulary.
"""

import pytest
from app.knowledge.term_engine import TermExplanationEngine, CATEGORIES


def test_categories_coverage():
    """Verify all 20 required domain categories exist."""
    assert len(CATEGORIES) == 20
    assert "Defense Terms" in CATEGORIES
    assert "Military Ranks" in CATEGORIES
    assert "Military Operations" in CATEGORIES
    assert "Border Terminology" in CATEGORIES
    assert "Government Departments" in CATEGORIES
    assert "Legal Terms" in CATEGORIES
    assert "Historical Words" in CATEGORIES
    assert "Ancient Words" in CATEGORIES
    assert "Stone Inscriptions" in CATEGORIES
    assert "Dynasties" in CATEGORIES
    assert "Kingdom Names" in CATEGORIES
    assert "Religious Terms" in CATEGORIES
    assert "Festivals" in CATEGORIES
    assert "Traditional Vocabulary" in CATEGORIES
    assert "Administrative Divisions" in CATEGORIES
    assert "Districts" in CATEGORIES
    assert "Organizations" in CATEGORIES
    assert "Named Persons" in CATEGORIES
    assert "Weapons (general references)" in CATEGORIES
    assert "Security Operations" in CATEGORIES


def test_dashain_explanation():
    """Verify Dashain term explanation output."""
    engine = TermExplanationEngine.get_instance()
    text = "हामीले दशैं पर्व हर्षोल्लासका साथ मनायौं।"
    spec_terms, explanations = engine.process(text, "npi_Deva")

    assert "Festivals" in spec_terms
    assert "Dashain" in spec_terms["Festivals"]

    dashain_exp = next((e for e in explanations if e["original"] == "दशैं"), None)
    assert dashain_exp is not None
    assert dashain_exp["translation"] == "Dashain"
    assert "Major Hindu festival" in dashain_exp["meaning"]


def test_vesak_explanation():
    """Verify Vesak term explanation output."""
    engine = TermExplanationEngine.get_instance()
    text = "වෙසක් උත්සවය වෙනුවෙන් සැරසිලි සූදානම් කර ඇත."
    spec_terms, explanations = engine.process(text, "sin_Sinh")

    assert "Festivals" in spec_terms
    assert "Vesak" in spec_terms["Festivals"]

    vesak_exp = next((e for e in explanations if e["original"] == "වෙසක්"), None)
    assert vesak_exp is not None
    assert vesak_exp["translation"] == "Vesak"
    assert "Buddhist festival" in vesak_exp["meaning"]


def test_nepal_army_explanation():
    """Verify Nepal Army term explanation output."""
    engine = TermExplanationEngine.get_instance()
    text = "नेपाली सेना को ब्यारेक र प्रधान सेनापति ले निरीक्षण गर्नुभयो।"
    spec_terms, explanations = engine.process(text, "npi_Deva")

    assert "Organizations" in spec_terms
    assert "Nepal Army" in spec_terms["Organizations"]
    assert "Military Ranks" in spec_terms
    assert "Chief of Army Staff" in spec_terms["Military Ranks"]

    army_exp = next((e for e in explanations if e["original"] == "नेपाली सेना"), None)
    assert army_exp is not None
    assert army_exp["translation"] == "Nepal Army"
    assert "Official land military force" in army_exp["meaning"]


def test_historical_stone_inscriptions():
    """Verify ancient stone inscription and dynasty detection."""
    engine = TermExplanationEngine.get_instance()
    text = "प्राचीन शिलालेख मा मल्ल वंश र काठमाडौं राज्य को इतिहास कोरिएको छ।"
    spec_terms, explanations = engine.process(text, "npi_Deva")

    assert "Stone Inscriptions" in spec_terms
    assert "Dynasties" in spec_terms
    assert "Kingdom Names" in spec_terms
