# SentinelTranslate AI — Backend

> 100% Offline AI-Powered Multilingual Document Intelligence Platform  
> Translates **Nepali** and **Sinhala** documents to English using local AI models.  
> **No internet required. No data leaves your device.**

---

## Architecture

```
Upload → Type Detection → OCR (PaddleOCR) → Language Detection (FastText)
       → Translation Memory Check (SQLite)
       → Vocabulary Injection (Domain KB)
       → Neural Translation (IndicTrans2 → NLLB fallback)
       → Cultural Context Extraction
       → NER (spaCy + Regex)
       → Quality Scoring
       → Audit Logging
       → Export (PDF / DOCX / JSON / TXT)
```

---

## Quick Start

### Prerequisites
- Python 3.11+
- ~8 GB free disk space (AI models)
- Windows 10+ / Linux / macOS

### 1. One-shot setup

```bash
cd "d:\SentinelTranslate AI\backend"
python setup.py
```

This will:
- Create a virtual environment (`.venv/`)
- Install all dependencies
- Download FastText language model
- Download spaCy `en_core_web_sm`
- Pre-cache HuggingFace models (IndicTrans2 + NLLB)

### 2. Start the backend

```bash
# Activate virtual environment
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux/macOS

# Start the server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 3. Start the frontend

```bash
# From the project root (d:\SentinelTranslate AI)
npm run dev
```

Frontend runs on http://localhost:5173 and proxies `/api/v1/*` to the backend.

---

## API Reference

Base URL: `http://localhost:8000/api/v1`  
Swagger UI: `http://localhost:8000/docs`  
ReDoc: `http://localhost:8000/redoc`

### Upload & Process

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/upload` | Upload a document (returns `job_id`) |
| `POST` | `/translate` | Full pipeline from `job_id` |
| `POST` | `/translate/text` | Translate raw text inline |
| `POST` | `/ocr` | OCR only (sandbox-editable result) |
| `POST` | `/detect-language` | Detect language of text |

### History & Download

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/history` | Paginated audit log (metadata only) |
| `GET` | `/download/{job_id}` | Get job metadata |

### Export

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/export/pdf` | Generate PDF report |
| `POST` | `/export/docx` | Generate Word document |
| `POST` | `/export/json` | Structured JSON export |
| `POST` | `/export/txt` | Plain text export |

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/system/health` | CPU, RAM, disk, service status |
| `GET` | `/system/models` | AI model load status |
| `GET` | `/system/performance` | Aggregate timing metrics |
| `GET` | `/system/cache` | Translation memory stats |
| `DELETE` | `/system/cache` | Clear translation cache |

---

## Supported Inputs

| Type | Extensions | Notes |
|------|-----------|-------|
| PDF | `.pdf` | Auto-routes: searchable → direct extract, scanned → OCR |
| Images | `.png`, `.jpg`, `.jpeg` | 150 DPI preprocessing |
| Text | `.txt` | Direct processing |
| Word | `.docx` | Paragraph extraction |

---

## AI Models

| Model | Purpose | Size | Status |
|-------|---------|------|--------|
| `ai4bharat/indictrans2-indic-en-1B` | Primary translation | ~2.4 GB | Primary |
| `facebook/nllb-200-distilled-600M` | Fallback translation | ~1.2 GB | Fallback |
| `PaddleOCR` | Text recognition | ~200 MB | OCR |
| `fasttext/lid.176.ftz` | Language detection | 917 KB | LID |
| `en_core_web_sm` | Named entity recognition | ~12 MB | NER |

---

## Project Structure

```
backend/
├── main.py                    # FastAPI app entry point
├── requirements.txt           # Python dependencies
├── setup.py                   # One-shot installer
├── pytest.ini                 # Test configuration
├── app/
│   ├── api/                   # Route handlers
│   │   ├── upload.py          # POST /upload
│   │   ├── translate.py       # POST /translate
│   │   ├── ocr.py             # POST /ocr
│   │   ├── language.py        # POST /detect-language
│   │   ├── history.py         # GET /history
│   │   ├── download.py        # GET /download/{job_id}
│   │   ├── export.py          # POST /export/*
│   │   └── system.py          # GET /system/*
│   ├── core/
│   │   ├── config.py          # Pydantic settings
│   │   ├── startup.py         # Model warmup, logging setup
│   │   └── exceptions.py      # Global exception handlers
│   ├── services/
│   │   ├── document_service.py # Full pipeline orchestrator
│   │   ├── pdf_service.py      # Intelligent PDF routing
│   │   ├── export_service.py   # TXT/DOCX/PDF/JSON export
│   │   └── quality_service.py  # Trust score computation
│   ├── ocr/
│   │   └── paddle_ocr.py       # PaddleOCR singleton
│   ├── language/
│   │   └── detector.py         # FastText + Unicode fallback
│   ├── translation/
│   │   ├── indic_trans.py      # IndicTrans2 wrapper
│   │   ├── nllb.py             # NLLB-200 wrapper
│   │   └── translator.py       # Unified translator
│   ├── cache/
│   │   └── translation_memory.py # SQLite-backed TM
│   ├── knowledge/
│   │   └── vocabulary.py       # Domain vocabulary manager
│   ├── context/
│   │   └── cultural.py         # Cultural context engine
│   ├── ner/
│   │   └── extractor.py        # spaCy + regex NER
│   ├── models/
│   │   └── audit.py            # SQLAlchemy ORM models
│   ├── database/
│   │   └── session.py          # Async SQLite session
│   ├── security/
│   │   └── file_security.py    # Secure file deletion
│   ├── audit/
│   │   └── logger.py           # Audit trail writer
│   ├── middleware/
│   │   └── cors.py             # CORS setup
│   └── utils/
│       └── file_utils.py       # File validation & temp management
├── data/
│   ├── fasttext/lid.176.ftz   # Language model (downloaded by setup.py)
│   └── knowledge/             # Domain vocabulary JSONs
│       ├── government.json
│       ├── legal.json
│       ├── defense.json
│       ├── tourism.json
│       ├── culture.json
│       ├── education.json
│       └── military.json
├── temp/                      # Ephemeral upload storage (auto-cleaned)
├── logs/                      # Rotating Loguru logs
│   ├── system.log
│   ├── error.log
│   └── performance.log
└── tests/
    ├── conftest.py
    ├── test_api.py
    ├── test_ocr.py
    ├── test_language.py
    ├── test_translation.py
    ├── test_pdf.py
    └── test_performance.py
```

---

## Running Tests

```bash
# All tests
pytest tests/ -v

# Specific module
pytest tests/test_language.py -v
pytest tests/test_api.py -v

# With coverage
pytest tests/ --cov=app --cov-report=html
```

---

## Security

- **100% offline** — zero external API calls
- **No telemetry** — no usage reporting, no analytics
- **Secure temp files** — null-byte overwrite before deletion
- **No content storage** — audit log stores only metadata (filename hash, timing)
- **No tracking** — session IDs are transient UUIDs

---

## Environment Variables

Create `.env` in the `backend/` directory to override defaults:

```ini
HOST=0.0.0.0
PORT=8000
DEBUG=false
MAX_FILE_SIZE_MB=50
OCR_DPI=150
OCR_MAX_PAGES=5
OCR_HIGH_CONFIDENCE_THRESHOLD=0.95
LOG_ROTATION=10 MB
```

---

## Hackathon Demo Checklist

- [ ] Backend running: `http://localhost:8000/docs` shows Swagger UI
- [ ] Health green: `/api/v1/system/health` returns `status: healthy`
- [ ] Upload Nepali DOCX → full translation pipeline
- [ ] Upload scanned Nepali PDF → OCR → translation
- [ ] Upload searchable Sinhala PDF → direct extraction → translation
- [ ] Translation memory: send same text twice → second is instant (cache hit)
- [ ] Cultural notes: text with "दशैं" returns Dashain explanation
- [ ] Export: download PDF/DOCX/JSON of translation result
- [ ] NER: entities highlighted in translated output
