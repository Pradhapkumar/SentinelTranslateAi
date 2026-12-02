"""
Security Middleware — SentinelTranslate AI
===========================================
Section 1: Defense-grade security headers & request protection middleware:
- Content Security Policy (CSP)
- X-Frame-Options (DENY)
- X-Content-Type-Options (nosniff)
- Strict-Transport-Security (HSTS)
- Referrer-Policy (strict-origin-when-cross-origin)
- X-XSS-Protection
- Server masking
- Request timeout protection
"""

import asyncio
from fastapi import Request, Response, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from loguru import logger


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Applies defense-grade security headers to all HTTP responses."""

    async def dispatch(self, request: Request, call_next) -> Response:
        try:
            # Enforce 60s timeout protection for heavy pipeline requests
            response = await asyncio.wait_for(call_next(request), timeout=60.0)
        except asyncio.TimeoutError:
            logger.warning(f"Request timeout on {request.url.path}")
            return JSONResponse(
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
                content={
                    "status": "error",
                    "error": "TIMEOUT_ERROR",
                    "message": "Processing time exceeded 60 seconds. Please try smaller documents.",
                },
            )
        except Exception as e:
            raise e

        # Security Headers
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline'; "
            "style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data: blob:; "
            "font-src 'self' data:; "
            "connect-src 'self'; "
            "object-src 'none'; "
            "frame-ancestors 'none';"
        )
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Server"] = "SentinelTranslate-SecurityEngine/1.0"

        return response
