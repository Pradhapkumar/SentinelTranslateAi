"""
Tests for Hybrid RAG Engine & Online LLM Help Chatbot API.
"""

import pytest
from fastapi.testclient import TestClient
from main import app
from app.rag.help_rag_engine import help_rag_engine

client = TestClient(app)


def test_rag_engine_index():
    assert help_rag_engine.is_indexed is True
    assert len(help_rag_engine.chunks) > 0


def test_rag_engine_search_defense():
    results = help_rag_engine.search("Nepal Army military ranks security", top_k=3)
    assert len(results) > 0
    assert "relevance_score" in results[0]


def test_rag_engine_search_traditional():
    results = help_rag_engine.search("Dashain Vesak Shilapatra stone inscription", top_k=3)
    assert len(results) > 0


@pytest.mark.asyncio
async def test_rag_generate_answer_async():
    result = await help_rag_engine.generate_answer_async("How does OCR work for scanned PDFs?")
    assert "answer" in result
    assert "sources" in result
    assert result["confidence"] > 0.0
    assert len(result["follow_up_questions"]) > 0


def test_help_chat_api_endpoint():
    response = client.post(
        "/api/v1/help/chat",
        json={"query": "What languages are supported?", "top_k": 3, "provider": "gemini"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert "answer" in data
    assert "sources" in data
    assert "mode" in data


def test_help_topics_api_endpoint():
    response = client.get("/api/v1/help/topics")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert len(data["topics"]) == 7


def test_help_providers_api_endpoint():
    response = client.get("/api/v1/help/providers")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert len(data["providers"]) >= 4
