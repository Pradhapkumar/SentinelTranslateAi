"""
Download API — /api/v1/download
=================================
Download processed results for a given job_id.
Returns JSON by default (same as /export/json).
"""

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.audit.logger import AuditLogger

router = APIRouter()


@router.get(
    "/download/{job_id}",
    summary="Get processing result for a job (JSON)",
)
async def download_result(job_id: str) -> JSONResponse:
    """
    Retrieve the audit metadata for a processed job.
    For full results (with translated text), use /export/* endpoints.
    """
    entries = await AuditLogger.get_history(limit=1, offset=0)
    matching = [e for e in entries if e.get("session_id") == job_id]

    if not matching:
        return JSONResponse(
            status_code=404,
            content={
                "status": "error",
                "error": "JOB_NOT_FOUND",
                "message": f"No results found for job_id '{job_id}'",
            },
        )

    return JSONResponse(content={
        "status": "success",
        "job_id": job_id,
        "metadata": matching[0],
    })
