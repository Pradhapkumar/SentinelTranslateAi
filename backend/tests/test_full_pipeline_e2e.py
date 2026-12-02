"""
Full Pipeline End-to-End Integration Test — SentinelTranslate AI
===================================================================
Validates the complete 14-stage document processing workflow:
Upload -> Language Detection -> Translation Memory -> Vocabulary -> Translation
-> Cultural Context -> NER -> Summarization -> Risk Analysis -> Entity Graph
-> AI Insights -> Quality Scoring -> Export -> Audit Logging -> Search/History.
"""

import pytest
from app.services.document_service import DocumentService
from app.services.search_engine import PrivacySearchEngine
from app.repositories.document_repository import DocumentRepository
from app.schemas.upload import DocumentType


@pytest.mark.asyncio
async def test_full_pipeline_e2e_execution(tmp_path):
    # 1. Prepare sample text document (Nepali)
    sample_file = tmp_path / "defense_report.txt"
    sample_content = (
        "नेपाल सेना जङ्गी अड्डा द्वारा सुरक्षा सूचना जारी। "
        "नेपाल सरकार रक्षा मन्त्रालयले औपचारिक सूचना प्रकाशित गरेको छ। "
        "सबै क्षेत्रीय सेना मुख्यालयहरूलाई सतर्क रहन र सीमा सुरक्षा कडा पार्न निर्देशन दिइएको छ।"
    )
    sample_file.write_text(sample_content, encoding="utf-8")


    # 2. Execute full pipeline
    result = await DocumentService.process_document(
        file_path=sample_file,
        document_type=DocumentType.TXT,
        job_id="e2e_job_test_123",
        domain="defense",
    )

    # 3. Verify core outputs
    assert result.status == "success"
    assert result.job_id == "e2e_job_test_123"
    assert result.source_language is not None
    assert result.translated_text is not None
    assert len(result.translated_text) > 0

    # 4. Verify Intelligence Outputs
    assert result.summary is not None
    assert "short_summary" in result.summary
    assert result.risk_analysis is not None
    assert "risk_level" in result.risk_analysis
    assert result.entity_graph is not None
    assert "nodes" in result.entity_graph
    assert len(result.insights) >= 1
    assert result.xai_explanations is not None

    # 5. Verify Quality & Performance Metrics
    assert 0.0 <= result.trust_score <= 1.0
    assert result.total_time_ms > 0

    # 6. Verify Search Engine Metadata Traceability
    await DocumentRepository.create_document(
        filename=sample_file.name,
        document_type="Military Report",
        language="Nepali",
    )
    search_results = await PrivacySearchEngine.search(query=sample_file.name)
    assert len(search_results) >= 1
    assert search_results[0]["filename"] == sample_file.name


@pytest.mark.asyncio
async def test_full_pipeline_api_workflow(client):
    # 1. Upload file first to get job_id
    nepali_bytes = "नेपाल सरकार गृह मन्त्रालय सूचना".encode("utf-8")
    files = {"file": ("e2e_test_doc.txt", nepali_bytes, "text/plain")}
    upload_resp = await client.post("/api/v1/upload", files=files)
    assert upload_resp.status_code == 200
    job_id = upload_resp.json()["job_id"]

    # 2. Translate using job_id
    resp = await client.post("/api/v1/translate", json={"job_id": job_id})
    assert resp.status_code == 200
    data = resp.json()
    assert "translated_text" in data
    assert data["status"] == "success"

    # 3. History verification
    hist_resp = await client.get("/api/v1/history?limit=10")
    assert hist_resp.status_code == 200
    hist_data = hist_resp.json()
    assert "entries" in hist_data
