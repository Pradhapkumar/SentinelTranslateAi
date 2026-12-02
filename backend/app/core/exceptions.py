"""
Global Exception Handlers — SentinelTranslate AI
=================================================
All exceptions are caught here and returned as structured JSON.
Stack traces are NEVER exposed to clients.
"""

import traceback
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from loguru import logger


def _error_response(status_code: int, error: str, message: str) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={
            "status": "error",
            "error": error,
            "message": message,
        },
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register all global exception handlers on the FastAPI app."""

    @app.exception_handler(SentinelError)
    async def sentinel_error_handler(
        request: Request, exc: SentinelError
    ) -> JSONResponse:
        logger.warning(f"SentinelError on {request.url}: {exc.message}")
        status_code = status.HTTP_400_BAD_REQUEST
        if isinstance(exc, FileTooLargeError):
            status_code = status.HTTP_413_REQUEST_ENTITY_TOO_LARGE
        return _error_response(status_code, exc.error_code, exc.message)

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        errors = exc.errors()
        fields = [f"{e['loc'][-1]}: {e['msg']}" for e in errors if e.get("loc")]
        logger.warning(f"Validation error on {request.url}: {fields}")
        return _error_response(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            "VALIDATION_ERROR",
            f"Request validation failed: {'; '.join(fields)}",
        )

    @app.exception_handler(ValueError)
    async def value_error_handler(
        request: Request, exc: ValueError
    ) -> JSONResponse:
        logger.error(f"ValueError on {request.url}: {exc}")
        return _error_response(
            status.HTTP_400_BAD_REQUEST,
            "VALUE_ERROR",
            str(exc),
        )

    @app.exception_handler(FileNotFoundError)
    async def file_not_found_handler(
        request: Request, exc: FileNotFoundError
    ) -> JSONResponse:
        logger.error(f"FileNotFoundError on {request.url}: {exc}")
        return _error_response(
            status.HTTP_404_NOT_FOUND,
            "FILE_NOT_FOUND",
            "Requested file or resource was not found.",
        )

    @app.exception_handler(PermissionError)
    async def permission_error_handler(
        request: Request, exc: PermissionError
    ) -> JSONResponse:
        logger.error(f"PermissionError on {request.url}: {exc}")
        return _error_response(
            status.HTTP_403_FORBIDDEN,
            "PERMISSION_DENIED",
            "Access to the requested resource is denied.",
        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        # Log full traceback internally — never expose to client
        logger.error(
            f"Unhandled exception on {request.url}\n"
            + traceback.format_exc()
        )
        return _error_response(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "INTERNAL_ERROR",
            "An internal error occurred. Please try again.",
        )


# ── Custom Application Exceptions ──────────────────────────────────────────

class SentinelError(Exception):
    """Base exception for SentinelTranslate AI."""
    def __init__(self, message: str, error_code: str = "SENTINEL_ERROR"):
        self.message = message
        self.error_code = error_code
        super().__init__(message)


class UnsupportedFileTypeError(SentinelError):
    def __init__(self, extension: str):
        super().__init__(
            f"File type '{extension}' is not supported.",
            "UNSUPPORTED_FILE_TYPE",
        )


class FileTooLargeError(SentinelError):
    def __init__(self, size_mb: float, max_mb: int):
        super().__init__(
            f"File size {size_mb:.1f}MB exceeds maximum allowed {max_mb}MB.",
            "FILE_TOO_LARGE",
        )


class OCRFailedError(SentinelError):
    def __init__(self, reason: str = "OCR processing failed"):
        super().__init__(reason, "OCR_FAILED")


class TranslationFailedError(SentinelError):
    def __init__(self, reason: str = "Translation failed"):
        super().__init__(reason, "TRANSLATION_FAILED")


class LanguageNotSupportedError(SentinelError):
    def __init__(self, lang: str):
        super().__init__(
            f"Language '{lang}' is not supported. Supported: Nepali, Sinhala.",
            "LANGUAGE_NOT_SUPPORTED",
        )


class ModelNotLoadedError(SentinelError):
    def __init__(self, model_name: str):
        super().__init__(
            f"Model '{model_name}' is not loaded. Please restart the server.",
            "MODEL_NOT_LOADED",
        )


class ExportError(SentinelError):
    def __init__(self, format_name: str, reason: str = ""):
        super().__init__(
            f"Export to {format_name} failed. {reason}".strip(),
            "EXPORT_ERROR",
        )
