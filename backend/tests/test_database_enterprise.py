"""
Unit & Integration Tests for Enterprise Database Architecture — SentinelTranslate AI
"""

import pytest
from pathlib import Path
from app.repositories.document_repository import DocumentRepository
from app.database.backup_manager import DatabaseBackupManager
from app.services.db_analytics_service import DatabaseAnalyticsService


@pytest.mark.asyncio
async def test_document_repository_crud():
    doc = await DocumentRepository.create_document(
        filename="test_government_notice.pdf",
        document_type="Government Notice",
        language="Nepali",
        page_count=2,
        file_size=10240,
        processing_time=150.0,
    )
    assert doc.id is not None
    assert doc.filename == "test_government_notice.pdf"

    # Save child relations
    saved = await DocumentRepository.save_full_pipeline_results(
        document_id=doc.id,
        ocr_text="श्री ५ को सरकार सूचना",
        ocr_quality=0.95,
        translated_text="His Majesty's Government Notice",
        translation_model="IndicTrans2",
        translation_quality=0.98,
        summary_data={"short_summary": "Government announcement", "key_points": ["Point 1"]},
        keywords=["Government", "Notice"],
        entities=[{"text": "His Majesty", "entity_type": "PERSON"}],
        risk_data={"risk_level": "Low Risk", "explanation": "Public notice"},
        insights=["Contains official seal"],
    )
    assert saved is True

    # Fetch with relations
    doc_rel = await DocumentRepository.get_document_with_relations(doc.id)
    assert doc_rel is not None
    assert len(doc_rel.translations) >= 1
    assert len(doc_rel.summaries) >= 1
    assert len(doc_rel.keywords) >= 1
    assert len(doc_rel.entities) >= 1
    assert len(doc_rel.risk_analyses) >= 1
    assert len(doc_rel.insights) >= 1


def test_database_backup_manager():
    # 1. Create Backup
    backup_info = DatabaseBackupManager.create_backup()
    assert backup_info["status"] == "success"
    backup_path = Path(backup_info["path"])
    assert backup_path.exists()

    # 2. Verify Integrity
    is_valid = DatabaseBackupManager.verify_backup(backup_path)
    assert is_valid is True

    # 3. List Backups
    backups = DatabaseBackupManager.list_backups()
    assert len(backups) >= 1


@pytest.mark.asyncio
async def test_database_analytics_service():
    analytics = await DatabaseAnalyticsService.get_analytics()
    assert "total_documents_processed" in analytics
    assert "language_distribution" in analytics
    assert "document_type_distribution" in analytics


@pytest.mark.asyncio
async def test_db_health_endpoint(client):
    resp = await client.get("/api/v1/system/db-health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "healthy"
    assert "engine" in data
    assert "analytics" in data


@pytest.mark.asyncio
async def test_db_backup_endpoint(client):
    resp = await client.post("/api/v1/system/backup")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "success"
