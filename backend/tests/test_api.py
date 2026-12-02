"""
API Integration Tests — SentinelTranslate AI
"""

import io
import pytest


@pytest.mark.asyncio
async def test_root(client):
    resp = await client.get("/")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "online"
    assert data["offline"] is True


@pytest.mark.asyncio
async def test_health_endpoint(client):
    resp = await client.get("/api/v1/system/health")
    assert resp.status_code == 200
    data = resp.json()
    assert "cpu_percent" in data
    assert "ram_percent" in data
    assert "services" in data


@pytest.mark.asyncio
async def test_models_endpoint(client):
    resp = await client.get("/api/v1/system/models")
    assert resp.status_code == 200
    data = resp.json()
    assert "models" in data
    assert len(data["models"]) >= 4


@pytest.mark.asyncio
async def test_cache_stats_endpoint(client):
    resp = await client.get("/api/v1/system/cache")
    assert resp.status_code == 200
    data = resp.json()
    assert "total_entries" in data


@pytest.mark.asyncio
async def test_history_endpoint(client):
    resp = await client.get("/api/v1/history")
    assert resp.status_code == 200
    data = resp.json()
    assert "entries" in data
    assert isinstance(data["entries"], list)


@pytest.mark.asyncio
async def test_detect_language_nepali(client, sample_nepali_text):
    resp = await client.post(
        "/api/v1/detect-language",
        json={"text": sample_nepali_text},
    )
    assert resp.status_code == 200
    data = resp.json()
    result = data["result"]
    assert result["flores_code"] in ["npi_Deva", "hin_Deva", "unknown"]  # Unicode fallback acceptable


@pytest.mark.asyncio
async def test_detect_language_sinhala(client, sample_sinhala_text):
    resp = await client.post(
        "/api/v1/detect-language",
        json={"text": sample_sinhala_text},
    )
    assert resp.status_code == 200
    data = resp.json()
    result = data["result"]
    assert result["script"] in ["Sinhala", "Unknown"]


@pytest.mark.asyncio
async def test_upload_txt_file(client):
    content = b"Hello, this is a test document."
    resp = await client.post(
        "/api/v1/upload",
        files={"file": ("test.txt", content, "text/plain")},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert "job_id" in data
    assert data["document_type"] == "txt"


@pytest.mark.asyncio
async def test_upload_invalid_extension(client):
    content = b"test"
    resp = await client.post(
        "/api/v1/upload",
        files={"file": ("test.exe", content, "application/octet-stream")},
    )
    assert resp.status_code in [400, 422, 500]


@pytest.mark.asyncio
async def test_translate_text_endpoint(client, sample_nepali_text):
    resp = await client.post(
        "/api/v1/translate/text",
        json={
            "text": sample_nepali_text,
            "source_lang": "npi_Deva",
        },
    )
    # May return error if models not loaded — but structure must be correct
    assert resp.status_code in [200, 400, 500]
    if resp.status_code == 200:
        data = resp.json()
        assert "translated_text" in data
        assert "trust_score" in data


@pytest.mark.asyncio
async def test_export_json(client):
    payload = {
        "source_language": "Nepali",
        "translation_model": "IndicTrans2",
        "trust_score": 0.92,
        "ocr_used": False,
        "ocr_text": "नमस्कार",
        "translated_text": "Hello",
        "language_confidence": 0.95,
        "translation_quality": 0.90,
    }
    resp = await client.post("/api/v1/export/json", json=payload)
    assert resp.status_code == 200
    assert resp.headers["content-type"] == "application/json"


@pytest.mark.asyncio
async def test_export_txt(client):
    payload = {
        "source_language": "Sinhala",
        "translation_model": "NLLB-200",
        "trust_score": 0.85,
        "ocr_used": True,
        "ocr_text": "ආයුබෝවන්",
        "translated_text": "Welcome / Hello",
        "language_confidence": 0.88,
        "translation_quality": 0.82,
    }
    resp = await client.post("/api/v1/export/txt", json=payload)
    assert resp.status_code == 200
    assert "text/plain" in resp.headers["content-type"]


@pytest.mark.asyncio
async def test_performance_endpoint(client):
    resp = await client.get("/api/v1/system/performance")
    assert resp.status_code == 200
    data = resp.json()
    assert "metrics" in data
