"""
Unit & Integration Tests for 15 AI Intelligence Features — SentinelTranslate AI
"""

import pytest
from app.services.intelligence.summarizer import DocumentSummarizer
from app.services.intelligence.keyword_extractor import KeywordExtractor
from app.services.intelligence.risk_analyzer import RiskAnalyzer
from app.services.intelligence.entity_graph import EntityGraphBuilder
from app.services.intelligence.doc_comparator import DocumentComparator
from app.services.intelligence.explainable_ai import ExplainableAIEngine
from app.services.intelligence.insights_engine import InsightsEngine


def test_document_summarizer():
    text = "The Ministry of Defense issued an official notice. All regional army headquarters were instructed to remain on alert. Patrols have been increased near the border."
    res = DocumentSummarizer.summarize(text)
    assert "short_summary" in res
    assert "detailed_summary" in res
    assert "key_points" in res
    assert len(res["key_points"]) >= 1


def test_keyword_extractor():
    text = "The Nepal Army headquarters issued a security assessment in Kathmandu."
    entities = [{"text": "Nepal Army", "entity_type": "ORG"}, {"text": "Kathmandu", "entity_type": "LOC"}]
    res = KeywordExtractor.extract_keywords(text, entities)
    assert "military_terms" in res
    assert "locations" in res
    assert "Kathmandu" in res["locations"]


def test_risk_analyzer_high_risk():
    text = "CLASSIFIED TOP SECRET DOCUMENT: Military operation threat level high."
    res = RiskAnalyzer.analyze_risk(text)
    assert res["risk_level"] == "High Risk"
    assert len(res["flagged_terms"]) > 0


def test_risk_analyzer_low_risk():
    text = "Standard public announcement regarding public holiday schedule."
    res = RiskAnalyzer.analyze_risk(text)
    assert res["risk_level"] == "Low Risk"


def test_entity_graph_builder():
    entities = [
        {"text": "General Sharma", "entity_type": "PERSON"},
        {"text": "Ministry of Defense", "entity_type": "ORG"},
        {"text": "Kathmandu", "entity_type": "LOC"},
    ]
    graph = EntityGraphBuilder.build_graph(entities)
    assert graph["node_count"] == 3
    assert graph["edge_count"] == 2
    assert len(graph["nodes"]) == 3


def test_document_comparator():
    text_a = "The meeting took place in Kathmandu on Monday."
    text_b = "The meeting took place in Kathmandu on Tuesday."
    res = DocumentComparator.compare(text_a, text_b)
    assert res["similarity_percent"] > 50.0
    assert len(res["added_text"]) >= 0


def test_explainable_ai():
    xai = ExplainableAIEngine.explain(
        ocr_confidence=0.96,
        source_language="Nepali",
        translation_model="IndicTrans2",
        trust_score=0.94,
        ocr_used=True,
    )
    assert "ocr_explanation" in xai
    assert "language_explanation" in xai
    assert "model_selection_explanation" in xai
    assert "trust_score_explanation" in xai


def test_insights_engine():
    entities = [{"text": "Passport A123456", "entity_type": "PASSPORT"}]
    insights = InsightsEngine.generate_insights(
        category="Passport",
        entities=entities,
        risk_level="Low Risk",
        trust_score=0.95,
        ocr_used=False,
    )
    assert isinstance(insights, list)
    assert len(insights) >= 2


@pytest.mark.asyncio
async def test_intelligence_api_endpoints(client):
    # Summary Endpoint
    resp = await client.post("/api/v1/summary", json={"text": "The army headquarters issued a security statement."})
    assert resp.status_code == 200
    assert "short_summary" in resp.json()

    # Risk Analysis Endpoint
    resp = await client.post("/api/v1/risk-analysis", json={"text": "Classified top secret report."})
    assert resp.status_code == 200
    assert resp.json()["risk_level"] == "High Risk"

    # Insights Endpoint
    resp = await client.post("/api/v1/insights", json={"category": "Military Report", "risk_level": "High Risk"})
    assert resp.status_code == 200
    assert "insights" in resp.json()
