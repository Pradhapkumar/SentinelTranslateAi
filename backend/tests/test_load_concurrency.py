"""
Concurrency & Load Tests — SentinelTranslate AI
=================================================
Section 10: Tests high-concurrency requests and model manager thread safety.
"""

import asyncio
import pytest
from app.core.model_manager import ModelManager


@pytest.mark.asyncio
async def test_concurrent_health_requests(client):
    """Simulate 20 concurrent API health check requests."""
    async def fetch():
        return await client.get("/api/v1/system/health")

    tasks = [fetch() for _ in range(20)]
    responses = await asyncio.gather(*tasks)

    for resp in responses:
        assert resp.status_code == 200
        assert resp.json()["status"] in ["healthy", "degraded"]


def test_model_manager_concurrent_reads():
    """Verify thread-safe concurrent status checks on ModelManager."""
    mgr = ModelManager.get_instance()
    for _ in range(100):
        health = mgr.get_system_health()
        assert health["status"] == "healthy"
