# Hackathon Demonstration & Judging Guide — SentinelTranslate AI

## 🏆 Presentation Elevator Pitch (30 Seconds)

> **"SentinelTranslate AI** is a 100% offline, defense-grade multilingual document intelligence platform. It processes, performs OCR, detects language, translates, summarizes, extracts entities, assesses security risks, and generates explainable AI insights for **Nepali** and **Sinhala** documents without sending a single byte over the internet or calling external APIs."

---

## ⏱️ 3-Minute Live Hackathon Demo Walkthrough

### Minute 1: 100% Offline Security & Document Upload
1. Point to the **"Running Completely Offline"** indicator on the Navbar and Dashboard.
2. Select **"Upload Center"** or **"Translate Text"**.
3. Load a sample **Nepali Government Gazette** or **Sinhala Military Report**.
4. Observe automatic MIME type checking and secure temp file handling.

### Minute 2: Multilingual OCR, Neural Translation & Cultural Knowledge
1. Watch the **Live Pipeline Progress Bar** move through PDF/Image preprocessing, PP-OCRv5 extraction, and Language Detection.
2. Point out **Auto-Routing**:
   - Nepali text automatically routes to **IndicTrans2 (AI4Bharat)**.
   - Sinhala text automatically routes to **NLLB-200 (Meta)**.
3. Highlight **Preserved Terminology & Cultural Notes**:
   - Festival names (e.g. *Dashain*, *Vesak*), military ranks, and government titles remain accurate with non-modifying cultural explanations.

### Minute 3: AI Intelligence Suite, XAI & PDF Export
1. Scroll to the **AI Intelligence Panel**:
   - **Smart Document Routing**: Classified as *Government Notice* or *Military Report*.
   - **Executive Summary**: 2-sentence summary + bullet points.
   - **Risk Analysis**: Flagged security classification (`High Risk` or `Low Risk`).
   - **Entity Relationship Graph**: Visual network linking `PERSON` $\rightarrow$ `ORG` $\rightarrow$ `LOC`.
   - **Explainable AI (XAI)**: Natural language explanation of why OCR confidence and Trust Score were calculated.
2. Click **"Export as PDF"** or **"Export as CSV"** to download the official defense report.

---

## ⚡ Quick Launch Instructions for Judges

### Windows (One-Click Launch)
Double-click `run_app.bat` or run:
```powershell
.\run_app.bat
```

### Docker (Isolated Container Launch)
```powershell
docker-compose up --build -d
```

### API Interactive Documentation
Navigate to `http://localhost:8000/docs` to test all 20+ endpoints in Swagger UI.
