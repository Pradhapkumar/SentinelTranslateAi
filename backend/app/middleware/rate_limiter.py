"""
Rate Limiter Middleware — SentinelTranslate AI
================================================
Section 1: In-memory sliding window rate limiter:
- Limits requests per client IP to prevent DoS
- Configurable limits for general API and upload endpoints
- 100% offline, zero external Redis dependency
"""

import time
from collections import defaultdict
from fastapi import Request, Response, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from loguru import logger


class RateLimiterMiddleware(BaseHTTPMiddleware):
    """In-memory rate limiter protecting local API endpoints."""

    def __init__(self, app, requests_per_minute: int = 120):
        super().__init__(app)
        self.requests_per_minute = requests_per_minute
        self.window_seconds = 60
        self.requests = defaultdict(list)

    async def dispatch(self, request: Request, call_next) -> Response:
        client_ip = request.client.host if request.client else "127.0.0.1"
        now = time.time()

        # Clean old timestamps outside sliding window
        window_start = now - self.window_seconds
        timestamps = [t for t in self.requests[client_ip] if t > window_start]
        self.requests[client_ip] = timestamps

        # Enforce rate limit (stricter limit on upload endpoints)
        limit = 30 if "/upload" in request.url.path else self.requests_per_minute

        if len(timestamps) >= limit:
            logger.warning(f"Rate limit exceeded for IP {client_ip} on {request.url.path}")
            return JSONResponse(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                content={
                    "status": "error",
                    "error": "RATE_LIMIT_EXCEEDED",
                    "message": "Too many requests. Please wait before retrying.",
                },
                headers={"Retry-After": "60"},
            )

        self.requests[client_ip].append(now)
        return await call_next(request)
