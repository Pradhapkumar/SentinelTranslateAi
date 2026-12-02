"""
Test Configuration — SentinelTranslate AI
==========================================
pytest conftest: shared fixtures, test client, async setup.
"""

import sys
from pathlib import Path

# Ensure backend directory is in sys.path
backend_dir = Path(__file__).resolve().parents[1]
if str(backend_dir) not in sys.path:
    sys.path.insert(0, str(backend_dir))

import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport

from main import app
from app.database.session import init_db


@pytest_asyncio.fixture(scope="session")
async def setup_db():
    """Initialize test database."""
    await init_db()


@pytest_asyncio.fixture
async def client(setup_db):
    """Async HTTP test client."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c


@pytest.fixture
def sample_nepali_text():
    return (
        "नेपाल सरकार\n\n"
        "सूचना पत्र\n\n"
        "प्रिय महोदय,\n\n"
        "दशैंको शुभकामना।\n\n"
        "भवदीय,\n"
        "सचिव"
    )


@pytest.fixture
def sample_sinhala_text():
    return (
        "ශ්‍රී ලංකා රජය\n\n"
        "නිවේදනය\n\n"
        "ගරු මහතා,\n\n"
        "වෙසක් පොහොය නිවාඩු දිනය.\n\n"
        "ලේකම්"
    )
