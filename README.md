<div align="center">

# SentinelTranslate AI

**100% Offline AI-Powered Multilingual Document Intelligence Platform**  
*Translates and analyzes **Nepali** and **Sinhala** documents into English using local neural & NLP models — zero external API calls, zero data leakage.*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-6.0-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](./Dockerfile)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-Manifests-326CE5?logo=kubernetes&logoColor=white)](./k8s)
[![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](./.github/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

</div>

---

## Overview

**SentinelTranslate AI** is an end-to-end, air-gapped document intelligence platform engineered for privacy-critical workflows (defense, legal, government, healthcare, and enterprise operations). It ingests scanned PDFs, native PDFs, images, Word documents, and raw text in **Nepali (Devanagari)** and **Sinhala**, runs a local OCR + NLP + neural translation pipeline, extracts structured intelligence, and exports audit-ready reports—without sending a single byte to external cloud APIs.

### Key Highlights

- **100% Offline & Air-Gapped:** All inference (OCR, language ID, neural translation, NER, and cultural/domain enrichment) runs locally.
- **Smart PDF & Image Pipeline:** Automatically routes searchable PDFs through direct text extraction (`PyMuPDF`) and scanned PDFs/images through `OpenCV` + `PaddleOCR` preprocessing with OCR error correction.
- **Dual Neural Translation + Chunking:** Uses `AI4Bharat IndicTrans2` (`ai4bharat/indictrans2-indic-en-1B`) with `Meta NLLB-200` (`facebook/nllb-200-distilled-600M`) fallback and paragraph-aware chunking for large documents.
- **SQLite Translation Memory:** Content-hashed translation cache for instant repeat lookups and deterministic latency savings.
- **Domain Knowledge Base & Cultural Context:** Custom vocabulary injection and 10+ domain glossaries (`defense`, `legal`, `government`, `medical`, `finance`, `military`, `culture`, `education`, `historical`, `tourism`) plus contextual cultural notes.
- **Document Intelligence & NER:** Automated document classification, risk analysis, summarization, entity graph generation, keyword extraction, quality/trust scoring, and `spaCy` + regex Named Entity Recognition (`PERSON`, `LOCATION`, `ORGANIZATION`, `DATE`, `PASSPORT`, `GOVERNMENT ID`, `MILITARY UNIT`, etc.).
- **Multi-Format Export & Audit Trail:** Exports results to **PDF** (`ReportLab`), **DOCX** (`python-docx`), **JSON**, and **TXT**; logs metadata-only audit trails in async SQLite and performs secure null-byte overwrite deletion for ephemeral uploads.
- **Interactive React Dashboard & RAG Help Assistant:** 15+ interactive pages including an OCR Sandbox, Live Translation Workspace, Knowledge Base Manager, Analytics, System Health Monitor, Audit Log Viewer, and an embedded Help AI Assistant.
- **Production DevOps:** Multi-stage `Dockerfile`, `docker-compose.yml`, Kubernetes manifests (`Deployment`, `HPA`, `Service/Ingress`, `ConfigMap`, `PV/PVC`), automated deployment scripts, and GitHub Actions CI (Bandit security scan, Pytest coverage, Docker build).

---

## System Architecture

```mermaid
graph TD
    Client["React 19 + TypeScript UI / REST Client"] --> FastAPI["FastAPI Gateway (Rate Limit, CORS, Security Headers)"]

    subgraph Document_Pipeline ["Local AI & Document Pipeline"]
        FastAPI --> DocSvc["Document Service Orchestrator"]
        DocSvc --> PDFSvc["PDF & Image Router (PyMuPDF / PaddleOCR + OpenCV)"]
        PDFSvc --> LangDet["Language Detector (FastText lid.176 + Unicode)"]
        LangDet --> TMCache["Translation Memory Cache (SQLite)"]
        TMCache --> Vocab["Domain Vocabulary & Cultural Context Engine"]
        Vocab --> Translator["Neural Translator (IndicTrans2 -> NLLB-200 Fallback)"]
        Translator --> NER["NER & Intelligence (spaCy, Risk, Insights, Summary)"]
        NER --> Quality["Quality Scoring & Audit Logger"]
    end

    Quality --> Export["Export Engine (PDF / DOCX / JSON / TXT)"]
```

---

## Tech Stack

| Layer | Technologies |
|-------|-------------|
| **Frontend** | React 19, TypeScript, Vite 8, Tailwind CSS v4, Zustand, React Router v7, Framer Motion, Recharts, Lucide Icons |
| **Backend API** | Python 3.10+, FastAPI, Uvicorn, Pydantic v2, SQLAlchemy (Async) + aiosqlite, Loguru |
| **AI / OCR / NLP** | PyTorch, HuggingFace Transformers (`IndicTrans2`, `NLLB-200`), PaddleOCR, OpenCV, PyMuPDF, FastText, spaCy (`en_core_web_sm`) |
| **Security & Export** | Security Headers & Rate Limiting Middleware, Secure File Wipe, Bandit, ReportLab (PDF), python-docx (DOCX) |
| **DevOps & Testing** | Docker, Docker Compose, Kubernetes (`k8s/`), GitHub Actions CI/CD, Pytest (`pytest-asyncio`, `pytest-cov`), Oxlint |

---

## Quick Start

### Option 1: Docker Compose (Backend)

```bash
docker compose up --build -d
```

- Backend API: `http://localhost:8000/api/v1`
- Interactive Swagger UI: `http://localhost:8000/docs`

### Option 2: Local Development (Backend + Frontend)

#### 1. Backend Setup

```bash
cd backend
python setup.py
```

`setup.py` creates `.venv`, installs dependencies from `requirements.txt`, downloads `en_core_web_sm` and FastText `lid.176.ftz`, and pre-caches the HuggingFace translation models *(requires ~8 GB free disk space for local models)*.

```bash
# Activate virtual environment
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux / macOS

# Start FastAPI server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### 2. Frontend Setup

From the repository root:

```bash
npm install
npm run dev
```

Open `http://localhost:5173` in your browser. Vite proxies `/api` requests to the backend.

> **Note:** Check [vite.config.ts](./vite.config.ts) if your backend runs on port `8000` vs `8001` and align the proxy target accordingly, or configure `backend/.env` from [backend/.env.example](./backend/.env.example).

---

## API Overview

Interactive OpenAPI documentation is available at `/docs` (Swagger UI) and `/redoc`.

| Category | Endpoints |
|----------|-----------|
| **Upload & OCR** | `POST /api/v1/upload`, `POST /api/v1/ocr`, `POST /api/v1/detect-language` |
| **Translation** | `POST /api/v1/translate`, `POST /api/v1/translate/text` |
| **Intelligence & Vocab** | `/api/v1/intelligence/*`, `/api/v1/vocab/*`, `/api/v1/help/*` |
| **History & Export** | `GET /api/v1/history`, `GET /api/v1/download/{job_id}`, `POST /api/v1/export/{pdf\|docx\|json\|txt}` |
| **System & Telemetry** | `GET /api/v1/system/health`, `/models`, `/performance`, `GET/DELETE /system/cache` |

A ready-to-import Postman collection is included at [docs/postman_collection.json](./docs/postman_collection.json).

---

## Project Structure

```text
SentinelTranslate AI/
├── .github/workflows/ci.yml   # GitHub Actions CI (Bandit, Pytest, Docker Build)
├── backend/
│   ├── main.py                # FastAPI entrypoint & middleware registration
│   ├── setup.py               # One-shot offline model & venv installer
│   ├── requirements.txt       # Pinned Python dependencies
│   ├── app/
│   │   ├── api/               # 11 REST route modules (upload, translate, ocr, intelligence, export...)
│   │   ├── core/              # Settings, lifecycle startup/shutdown, model manager, exceptions
│   │   ├── ocr/               # PaddleOCR engine, image preprocessing, OCR error correction
│   │   ├── language/          # FastText + Unicode script language detection
│   │   ├── translation/       # IndicTrans2, NLLB-200, dictionary & chunked translator
│   │   ├── ner/               # spaCy + regex entity extractor
│   │   ├── knowledge/         # Domain glossary & term explanation engine
│   │   ├── context/           # Cultural context enrichment
│   │   ├── rag/               # Offline/hybrid Help AI RAG engine
│   │   ├── services/          # Document orchestrator, PDF router, risk/insights/summarizer, export
│   │   ├── cache/             # SQLite translation memory
│   │   ├── security/          # Secure file deletion & validation
│   │   ├── middleware/        # CORS, security headers, rate limiter
│   │   └── models/ & schemas/ # SQLAlchemy ORM models & Pydantic schemas
│   ├── data/knowledge/        # 10 domain JSON glossaries (defense, legal, medical, etc.)
│   └── tests/                 # 25 automated test & benchmark modules
├── src/
│   ├── pages/                 # Dashboard, UploadCenter, TranslatePDF, OCRSandbox, NER, Analytics, Audit...
│   ├── components/            # Layout, UI primitives, animations, FloatingChatbot
│   ├── stores/                # Zustand state store
│   └── utils/                 # API client & helpers
├── docs/                      # Architecture, API docs, sequence diagrams, ops & DR manuals
├── k8s/                       # Kubernetes Deployment, HPA, Service/Ingress, ConfigMap, PV/PVC
├── Dockerfile                 # Multi-stage non-root backend container
└── docker-compose.yml         # Container orchestration with persistent volumes
```

---

## Testing & Verification

### Backend (Pytest + Coverage)

```bash
cd backend
pytest tests/ -v
pytest --cov=app --cov-report=term-missing
```

### Frontend (Lint + TypeScript + Production Build)

```bash
npm run lint
npm run build
```

---

## Documentation

Detailed engineering documentation is available in [`docs/`](./docs):

- [Architecture Overview](./docs/ARCHITECTURE.md)
- [API Documentation](./docs/API_DOCUMENTATION.md)
- [Developer Guide](./docs/DEVELOPER_GUIDE.md)
- [Pipeline Flowchart](./docs/PIPELINE_FLOWCHART.md)
- [Sequence Diagram](./docs/SEQUENCE_DIAGRAM.md)
- [Operations Manual](./docs/OPERATIONS_MANUAL.md)
- [Disaster Recovery](./docs/DISASTER_RECOVERY.md)
- [Testing Report](./docs/TESTING_REPORT.md)
- [Backend Guide](./backend/README.md)

---

## License

This project is licensed under the **MIT License** — see [LICENSE](./LICENSE) for details.

## Author

**Pradhap Kumar**
