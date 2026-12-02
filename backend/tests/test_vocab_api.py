"""
Unit & Integration Tests for Custom Vocabulary API — SentinelTranslate AI
"""

import pytest


@pytest.mark.asyncio
async def test_custom_vocab_crud(client):
    # 1. Add Term
    payload = {
        "source_language": "npi_Deva",
        "native_term": "परीक्षण शब्द",
        "english_term": "Test Term",
        "domain": "test",
    }
    resp = await client.post("/api/v1/vocabulary", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "success"
    term_id = data["term"]["id"]

    # 2. Search Term
    resp = await client.get("/api/v1/vocabulary?query=Test")
    assert resp.status_code == 200
    assert resp.json()["total"] >= 1

    # 3. Delete Term
    resp = await client.delete(f"/api/v1/vocabulary/{term_id}")
    assert resp.status_code == 200
    assert resp.json()["status"] == "success"
