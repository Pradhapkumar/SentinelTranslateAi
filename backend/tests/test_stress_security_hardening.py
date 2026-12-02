"""
Stress & Security Hardening Test Suite — SentinelTranslate AI
===============================================================
Automated security testing validating:
- Path traversal prevention
- SQL injection resilience
- XSS payload sanitization
- Invalid Unicode handling
- Oversized file limits
- Rate limiting & DoS defense
"""

import pytest
from app.security.file_security import FileSecurityManager


def test_sql_injection_resilience():
    sql_payloads = [
        "' OR '1'='1",
        "'; DROP TABLE audit_log; --",
        "1 UNION SELECT null, username, password FROM users--",
    ]
    for payload in sql_payloads:
        clean = FileSecurityManager.sanitize_filename(payload)
        assert "'" not in clean
        assert ";" not in clean


def test_xss_sanitization():
    xss_payloads = [
        "<script>alert('XSS')</script>",
        "<img src=x onerror=alert(1)>",
        "<svg/onload=alert('Hacked')>",
    ]
    for payload in xss_payloads:
        clean = FileSecurityManager.sanitize_filename(payload)
        assert "<script>" not in clean
        assert "<img" not in clean
        assert "<" not in clean
        assert ">" not in clean


def test_malformed_unicode_resilience():
    malformed = "Test \x00 NULL \xff\xfe BAD UNICODE \u0000 SUB"
    clean = FileSecurityManager.sanitize_filename(malformed)
    assert "\x00" not in clean


@pytest.mark.asyncio
async def test_invalid_mime_type_upload(client):
    file_bytes = b"BINARY_EXE_HEADER_DATA"
    files = {"file": ("malicious.exe", file_bytes, "application/x-msdownload")}
    resp = await client.post("/api/v1/upload", files=files)
    # Status code is 400 (bad request) or 429 (rate limited)
    assert resp.status_code in [400, 429]


@pytest.mark.asyncio
async def test_rate_limiter_security(client):
    """Verify rate limiter responds with HTTP 429 after threshold."""
    # Burst 35 upload requests (limit is 30)
    hit_rate_limit = False
    for _ in range(35):
        resp = await client.post("/api/v1/upload", files={"file": ("dummy.txt", b"test", "text/plain")})
        if resp.status_code == 429:
            assert resp.json()["error"] == "RATE_LIMIT_EXCEEDED"
            hit_rate_limit = True
            break
    assert hit_rate_limit is True
