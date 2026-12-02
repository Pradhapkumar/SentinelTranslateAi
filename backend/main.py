"""
SentinelTranslate AI — FastAPI Application Entry Point
======================================================
Production-ready, 100% offline multilingual document intelligence platform.
Translates Nepali and Sinhala documents to English using local AI models.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from loguru import logger

from app.core.config import settings
from app.core.startup import startup_handler, shutdown_handler
from app.core.exceptions import register_exception_handlers
from app.api import upload, translate, ocr, language, history, download, export, system, intelligence, vocab_api, help_chat
from app.middleware.cors import setup_cors
from app.middleware.security_middleware import SecurityHeadersMiddleware
from app.middleware.rate_limiter import RateLimiterMiddleware


# ── Lifespan (startup + shutdown) ──────────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle — model warmup and graceful teardown."""
    await startup_handler()
    yield
    await shutdown_handler()


# ── App Factory ────────────────────────────────────────────────────────────
def create_app() -> FastAPI:
    application = FastAPI(
        title="SentinelTranslate AI",
        description=(
            "100% Offline AI-Powered Multilingual Document Intelligence Platform. "
            "Translates Nepali and Sinhala documents to English using local AI models. "
            "No internet connection required. No data leaves the device."
        ),
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )

    # Security Middlewares
    application.add_middleware(SecurityHeadersMiddleware)
    application.add_middleware(RateLimiterMiddleware, requests_per_minute=120)

    # CORS
    setup_cors(application)

    # Exception handlers
    register_exception_handlers(application)

    # API prefix
    prefix = settings.API_V1_PREFIX

    application.include_router(upload.router,   prefix=prefix, tags=["Upload"])
    application.include_router(translate.router, prefix=prefix, tags=["Translation"])
    application.include_router(ocr.router,       prefix=prefix, tags=["OCR"])
    application.include_router(language.router,  prefix=prefix, tags=["Language Detection"])
    application.include_router(history.router,   prefix=prefix, tags=["History"])
    application.include_router(download.router,  prefix=prefix, tags=["Download"])
    application.include_router(export.router,    prefix=prefix, tags=["Export"])
    application.include_router(system.router,    prefix=prefix, tags=["System"])
    application.include_router(intelligence.router, prefix=prefix, tags=["AI Intelligence"])
    application.include_router(vocab_api.router, prefix=prefix, tags=["Custom Vocabulary"])
    application.include_router(help_chat.router, prefix=prefix, tags=["Help AI Chatbot"])

    @application.get("/", tags=["Root"])
    async def root():
        return {
            "status": "online",
            "name": "SentinelTranslate AI",
            "version": "1.0.0",
            "offline": True,
            "docs": "/docs",
        }

    return application


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        workers=1,  # Single worker — models are singletons
        log_level="info",
    )
