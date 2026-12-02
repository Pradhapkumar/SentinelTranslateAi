# SentinelTranslate AI — Security, Performance & Deployment Guide

## 1. Overview & Offline Privacy Guarantee

**SentinelTranslate AI** is a defense-grade, 100% offline multilingual document intelligence platform designed to translate **Nepali** and **Sinhala** documents to **English** using local AI models.

> [!IMPORTANT]
> **Offline Privacy Guarantee**:
> - Zero external network calls at runtime.
> - Zero telemetry, cloud analytics, or external logging.
> - No API keys or remote authentication required.
> - Temporary image buffers are overwritten with null bytes (`0x00`) before file unlinking.
> - Raw OCR text and translation payloads are never saved to disk logs or audit logs (metadata only).

---

## 2. Security Architecture

```
[Incoming Request]
       │
       ▼
┌─────────────────────────────────────────────────────────────┐
│ SecurityHeadersMiddleware                                   │
│ Enforces CSP, HSTS, X-Frame-Options: DENY, XSS Protection  │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ RateLimiterMiddleware                                       │
│ In-memory sliding window rate limiter (120 rpm / IP)        │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ FileSecurityManager                                         │
│ Sanitizes filenames, randomizes temp UUIDs, blocks traversal │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 14-Model Local Pipeline Execution (CPU Only)                │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ Null-Byte Overwriter (0x00 Secure Wipe before Unlink)       │
└─────────────────────────────────────────────────────────────┘
```

---

## 3. Installation & Deployment Guide

### Prerequisites
- Python 3.10+
- Docker & Docker Compose (optional for containerized deployment)
- ~8 GB disk space (for local model weight caching)

### Option 1: Docker Container Deployment (One-Command)

**Windows PowerShell:**
```powershell
.\deploy.ps1
```

**Linux / macOS Bash:**
```bash
chmod +x deploy.sh
./deploy.sh
```

**Or using Docker Compose directly:**
```bash
docker-compose up --build -d
```

### Option 2: Local Python Bare-Metal Setup

```bash
cd backend

# Create virtualenv
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Linux/macOS

# Install dependencies
pip install -r requirements.txt

# Start backend server
python main.py
```

---

## 4. API Reference

Base URL: `http://localhost:8000/api/v1`

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Root status check (confirms offline state) |
| `GET` | `/api/v1/system/health` | Live system health (CPU, RAM, loaded models) |
| `GET` | `/api/v1/system/performance` | Aggregated execution time metrics |
| `POST` | `/api/v1/upload` | Upload & validate document |
| `POST` | `/api/v1/translate` | Full 14-model pipeline execution |
| `POST` | `/api/v1/export/txt` | Export plain text report |
| `POST` | `/api/v1/export/pdf` | Export formatted PDF report |
| `POST` | `/api/v1/export/docx` | Export Word document |
| `POST` | `/api/v1/export/json` | Export structured JSON |
| `POST` | `/api/v1/export/csv` | Export structured CSV report |

---

## 5. Automated Testing Suite

To run all security, unit, integration, memory leak, and stress tests:

```bash
cd backend
pytest
```
