# SentinelTranslate AI

> **100% Offline AI-Powered Multilingual Document Intelligence Platform**  
> Translates **Nepali** and **Sinhala** documents (PDFs, scanned images, DOCX, and raw text) into **English** using local AI models — with OCR, NER, cultural context extraction, domain vocabulary injection, and document risk/quality analytics. **No internet required. No data leaves your device.**

![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat-square&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-6.0-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Manifests-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## Key Capabilities

- **Multi-Format Document Ingestion:** Automatically routes native searchable PDFs (PyMuPDF), scanned PDFs/images (PaddleOCR + OpenCV preprocessing), `.docx`, and raw text.
- **Offline Neural Translation Pipeline:** Translates Nepali and Sinhala to English locally via **IndicTrans2** with **NLLB-200** fallback, chunking long documents along paragraph boundaries while preserving structure.
- **Interactive OCR Sandbox:** Inspect, edit, and correct OCR-extracted text before running translation.
- **Document Intelligence & NER:** Extracts named entities (spaCy + Regex — people, organizations, locations, dates, IDs, military units), generates summaries, keywords, risk alerts, document comparisons, and translation quality scores.
- **Domain Knowledge Base & Cultural Context:** Injects domain-specific terminology across specialized categories (`defense`, `legal`, `medical`, `finance`, `government`, `historical`, `culture`, etc.) with contextual term explanations.
- **Translation Memory & Audit Trail:** SQLite-backed translation memory cache and structured audit logging for traceability.
- **Multi-Format Export:** Export translated reports as **PDF**, **DOCX**, **JSON**, or **TXT**.
- **Built-in Help Assistant & Analytics:** Includes an integrated RAG help chatbot, analytics dashboard, and real-time system health / model status monitoring.

---

## System Architecture

```mermaid
graph TD
    UI["React + TypeScript Web UI (Vite / Tailwind)"] --> API["FastAPI Gateway + Security & Rate-Limit Middleware"]

    subgraph Pipeline["Offline Document Intelligence Pipeline"]
        API --> DocSvc["Document Service Orchestrator"]
        DocSvc --> OCR["PyMuPDF / PaddleOCR + Error Correction"]
        OCR --> Lang["Language Detection (FastText + Unicode Fallback)"]
        Lang --> TM["Translation Memory Cache (SQLite)"]
        TM --> Vocab["Domain Knowledge & Custom Vocabulary Injection"]
        Vocab --> Trans["Neural Translation (IndicTrans2 / NLLB-200)"]
        Trans --> Intel["NER (spaCy) • Cultural Context • Insights • Quality Score"]
    end

    Intel --> Audit["Audit Logger (SQLite)"]
    Intel --> Export["Exporter (PDF / DOCX / JSON / TXT)"]
```

---

## Tech Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React 19, TypeScript, Vite, Tailwind CSS v4, Zustand, React Router, Framer Motion, Recharts, Lucide Icons |
| **Backend API** | FastAPI, Uvicorn, Pydantic v2, SQLAlchemy (async) + aiosqlite, Loguru |
| **AI / NLP / OCR** | PyTorch, HuggingFace Transformers (`IndicTrans2`, `NLLB-200`), PaddleOCR, OpenCV, FastText, spaCy |
| **Documents & Export** | PyMuPDF (`fitz`), pdfminer.six, python-docx, ReportLab |
| **Testing & Security** | Pytest, pytest-asyncio, pytest-cov, Oxlint, Bandit, Security Headers & Rate Limiting Middleware |
| **DevOps** | Docker, Docker Compose, Kubernetes (`k8s/`), GitHub Actions CI/CD |

---

## Quick Start

### Option 1: Docker Compose (Backend)

```bash
docker compose up --build
```

The FastAPI backend will start on `http://localhost:8000` with Swagger docs at `http://localhost:8000/docs`.

### Option 2: Local Development

#### 1. Backend Setup
> Requires Python 3.10+ and ~8 GB free disk space for cached AI models.

```bash
cd backend
python setup.py
```

Activate the virtual environment and start the API server:

```bash
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### 2. Frontend Setup

From the repository root:

```bash
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

---

## Project Structure

```text
SentinelTranslate AI/
├── backend/
│   ├── app/
│   │   ├── api/            # FastAPI route handlers (upload, translate, ocr, ner, export, system, etc.)
│   │   ├── core/           # Configuration, model manager, startup lifecycle, exception handlers
│   │   ├── database/       # Async SQLite session & backup manager
│   │   ├── knowledge/      # Domain vocabulary & term explanation engine
│   │   ├── language/       # FastText + Unicode script language detection
│   │   ├── middleware/     # CORS, rate limiting, security headers
│   │   ├── ner/            # spaCy + regex entity extraction
│   │   ├── ocr/            # PaddleOCR, image preprocessing & error correction
│   │   ├── rag/            # Help RAG engine
│   │   ├── services/       # Document orchestration, intelligence, risk, quality, PDF & export
│   │   └── translation/    # IndicTrans2, NLLB-200 & dictionary translation engines
│   ├── data/knowledge/     # Offline domain knowledge JSON files
│   ├── tests/              # Pytest test suite
│   ├── main.py             # FastAPI entry point
│   └── requirements.txt
├── src/
│   ├── components/         # Layout, animations, UI primitives & floating chatbot
│   ├── pages/              # Dashboard, Translate (PDF/Image/Text), OCR Sandbox, NER, Analytics, Audit, Health
│   ├── stores/             # Zustand state management
│   └── utils/              # API client & helpers
├── docs/                   # Architecture, API, Sequence, Pipeline, Operations & Testing docs
├── k8s/                    # Kubernetes Deployment, Service/Ingress, HPA, ConfigMap & PVC manifests
├── .github/workflows/      # CI/CD pipeline (Bandit security scan, Pytest, Docker build)
├── Dockerfile
└── docker-compose.yml
```

---

## Documentation

Detailed engineering documentation is available in [`docs/`](docs/) and [`backend/README.md`](backend/README.md):

- [Architecture Overview](docs/ARCHITECTURE.md)
- [API Documentation](docs/API_DOCUMENTATION.md) & [Postman Collection](docs/postman_collection.json)
- [Pipeline Flowchart](docs/PIPELINE_FLOWCHART.md) & [Sequence Diagram](docs/SEQUENCE_DIAGRAM.md)
- [Developer Guide](docs/DEVELOPER_GUIDE.md)
- [Operations Manual](docs/OPERATIONS_MANUAL.md) & [Disaster Recovery](docs/DISASTER_RECOVERY.md)
- [Testing Report](docs/TESTING_REPORT.md)

---

## License

This project is licensed under the [MIT License](LICENSE).
