"""
Unit Tests for System Version & Build Metadata API — SentinelTranslate AI
"""

import pytest


@pytest.mark.asyncio
async def test_version_endpoint(client):
    resp = await client.get("/api/v1/system/version")
    assert resp.status_code == 200
    data = resp.json()
    assert data["version"] == "1.0.0"
    assert data["offline"] is True


@pytest.mark.asyncio
async def test_build_metadata_endpoint(client):
    resp = await client.get("/api/v1/system/build")
    assert resp.status_code == 200
    data = resp.json()
    assert "build_number" in data
    assert "git_commit" in data
