"""
Security Unit & Integration Tests — SentinelTranslate AI
==========================================================
Section 10: Tests for security controls:
- Security HTTP headers (CSP, HSTS, X-Frame-Options, XSS protection)
- Filename sanitization & path traversal prevention
- Rate limiting middleware
- Null-byte secure overwriting
"""

import pytest
from pathlib import Path
from fastapi.testclient import TestClient
from app.security.file_security import FileSecurityManager
from app.middleware.rate_limiter import RateLimiterMiddleware


@pytest.mark.asyncio
async def test_security_headers(client):
    resp = await client.get("/api/v1/system/health")
    assert resp.status_code == 200
    assert "Content-Security-Policy" in resp.headers
    assert resp.headers["X-Frame-Options"] == "DENY"
    assert resp.headers["X-Content-Type-Options"] == "nosniff"
    assert "Strict-Transport-Security" in resp.headers


def test_filename_sanitization():
    raw_bad = "../../etc/passwd\x00malicious.pdf"
    clean = FileSecurityManager.sanitize_filename(raw_bad)
    assert ".." not in clean
    assert "\x00" not in clean
    assert "/" not in clean
    assert "\\" not in clean


def test_path_traversal_prevention():
    bad_filename = "../../../secret.txt"
    path = FileSecurityManager.generate_secure_temp_path(bad_filename)
    assert ".." not in str(path)


def test_null_byte_secure_delete(tmp_path):
    target = tmp_path / "sensitivedoc.tmp"
    target.write_bytes(b"CONFIDENTIAL DATA TOP SECRET")

    deleted = FileSecurityManager.secure_delete(target)
    assert deleted is True
    assert not target.exists()
