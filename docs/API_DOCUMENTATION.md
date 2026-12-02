# SentinelTranslate AI — API Documentation

## Overview

The SentinelTranslate AI API is built with FastAPI. It operates 100% offline with zero cloud API dependencies.

- Base URL: `http://localhost:8000/api/v1`
- Interactive Swagger UI: `http://localhost:8000/docs`
- ReDoc UI: `http://localhost:8000/redoc`

---

## Key Endpoints

### 1. Document Upload
- **POST** `/upload`
- **Content-Type**: `multipart/form-data`
- **Request Body**: `file` (PDF, Image, DOCX, TXT)
- **Response**:
```json
{
  "job_id": "job_a1b2c3d4",
  "filename": "military_report.pdf",
  "file_size_kb": 124.5,
  "document_type": "PDF",
  "status": "uploaded"
}
```

---

### 2. Full Translation & Intelligence Pipeline
- **POST** `/translate`
- **Request Body**:
```json
{
  "job_id": "job_a1b2c3d4",
  "domain": "defense"
}
```
- **Response**: `FullPipelineResponse`
```json
{
  "status": "success",
  "job_id": "job_a1b2c3d4",
  "ocr_used": true,
  "ocr_text": "नेपाली सेना र रक्षा मन्त्रालय",
  "source_language": "Nepali",
  "source_language_code": "npi_Deva",
  "language_confidence": 0.992,
  "translated_text": "Nepal Army and Ministry of Defence",
  "translation_model": "IndicTrans2",
  "translation_quality": 0.94,
  "specialized_terms": {
    "Organizations": ["Nepal Army"],
    "Government Departments": ["Ministry of Defence"]
  },
  "term_explanations": [
    {
      "original": "नेपाली सेना",
      "translation": "Nepal Army",
      "category": "Organizations",
      "meaning": "Official land military force of Nepal responsible for defense and national security."
    }
  ],
  "pages_processed": 1,
  "words_processed": 5,
  "message": null,
  "entities": [
    {
      "id": 1,
      "text": "Nepal Army",
      "entity_type": "MILITARY_UNIT",
      "label": "Military Unit / Force",
      "confidence": 0.92
    }
  ],
  "trust_score": 0.95,
  "insights": [
    "Military document detected.",
    "Government notice detected.",
    "Contains official department."
  ]
}
```

---

### 3. Unsupported Language Response
If a document in a non-supported language (e.g. English, Hindi, French) is uploaded, the API returns:
```json
{
  "status": "unsupported_language",
  "job_id": "job_xyz789",
  "source_language": "English",
  "source_language_code": "eng_Latn",
  "language_confidence": 0.985,
  "translated_text": "This prototype currently supports only Nepali and Sinhala documents.",
  "message": "This prototype currently supports only Nepali and Sinhala documents.",
  "trust_score": 0.0
}
```

---

### 4. Custom Vocabulary Management
- **GET** `/vocab`
- **POST** `/vocab`
- **DELETE** `/vocab/{term}`
