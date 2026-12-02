# SentinelTranslate AI — Developer Guide

## Local Environment Setup

### Prerequisites
- Python 3.10+
- Node.js 18+ and npm
- PyTorch & Transformers (for local offline IndicTrans2 / NLLB-200 inference)

### Running Backend (FastAPI)
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
Backend server runs on `http://localhost:8000`.

### Running Frontend (Vite + React + Tailwind)
```powershell
npm install
npm run dev
```
Frontend application runs on `http://localhost:5173`.

---

## Testing & Benchmarks

### Run PyTest Test Suite
```powershell
cd backend
pytest -v
```

### Run Performance Benchmarks
```powershell
cd backend
python tests/run_benchmarks.py
```

---

## Security & Privacy Guidelines

1. **100% Offline Air-Gapped Operation**: No external HTTP requests are made. All models and vocabularies run strictly locally on CPU/GPU.
2. **Secure Temp Cleanup**: Temporary images and files generated during OCR processing are securely deleted immediately after request processing.
3. **No Content Logging**: Document text contents are never stored in log files; only job IDs and execution metadata are tracked.
