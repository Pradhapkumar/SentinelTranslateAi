# Enterprise Operations & Administration Manual — SentinelTranslate AI

## 1. System Administration & Operations Guide

**SentinelTranslate AI** is engineered for air-gapped, zero-trust military, intelligence, and government network deployments.

### Daily Operations Checklist
- Check system status: `GET /api/v1/system/health`
- Check database metrics: `GET /api/v1/system/db-health`
- Verify backup status: `POST /api/v1/system/backup`

---

## 2. Maintenance & Log Rotation Policy

- **Rotating Logs**: Configured via Loguru in `backend/app/core/startup.py`.
  - Max Size: `10 MB` per file.
  - Compression: `ZIP`.
  - Retention: `30 days`.
- **Log Files**:
  - `logs/system.log`: General operational events.
  - `logs/audit.log`: Document processing metadata.
  - `logs/performance.log`: Execution latencies (`PERF`).
  - `logs/security.log`: Rate limiting and path traversal events (`SECURITY`).

---

## 3. Troubleshooting Guide

| Issue | Potential Cause | Resolution |
|---|---|---|
| **HTTP 504 Timeout** | Upload file size exceeds CPU processing budget | Reduce document page count to <= 5 pages or 150 DPI rendering. |
| **HTTP 429 Rate Limit** | Request burst threshold exceeded | Wait 60 seconds before retrying API requests. |
| **Model Warmup Failure** | Missing local cache weights | Ensure model cache volume is mounted at `~/.cache`. |
| **Database Lock Exception** | Concurrent SQLite write lock contention | Automatic retry mechanism handles transient locks; run `POST /api/v1/system/backup` to clear wal logs. |
