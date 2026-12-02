# SentinelTranslate AI — Architecture Documentation

## System Architecture

SentinelTranslate AI is an offline AI-powered Document Intelligence Platform specifically engineered for translating and analyzing **Nepali** and **Sinhala** documents to natural **English**.

```mermaid
graph TD
    Client[Web UI / REST API Client] --> FastAPI[FastAPI Gateway]
    
    subgraph Security & Middleware
        FastAPI --> Cors[CORS Setup]
        FastAPI --> SecHeader[Security Headers]
        FastAPI --> RateLimit[Rate Limiter]
    end

    subgraph Document Processing Pipeline
        SecHeader --> DocService[Document Service Orchestrator]
        DocService --> PDFSvc[PDF Service - PyMuPDF / PaddleOCR]
        DocService --> OCRError[OCR Error Corrector]
        DocService --> LangDet[Language Detector - FastText / Unicode]
        DocService --> TermEng[Term Explanation Engine - 20 Categories]
        DocService --> Translator[Translator Engine - IndicTrans2 / NLLB Chunking]
        DocService --> NER[NER Extractor - spaCy + Regex]
        DocService --> Intel[AI Insights Engine]
        DocService --> Quality[Quality Scoring Engine]
    end

    subgraph Storage & Knowledge
        Translator --> TM[Translation Memory Cache]
        TermEng --> Vocab[Offline Vocabulary Manager]
        DocService --> Audit[Audit Logger - SQLite]
    end
```

## Component Breakdown

1. **FastAPI Gateway**: Single worker, thread-safe REST service exposing production OpenAPI endpoints.
2. **Language Detector**: Employs FastText `lid.176.ftz` with Unicode codepoint script fallbacks for Devanagari and Sinhala script validation.
3. **Term Explanation Engine**: Categorizes specialized terms into 20 domains and produces separate contextual explanation panels.
4. **Intelligent Chunk Translator**: Splits large (100–10,000+ page/word) documents into 500–800 word chunks along paragraph boundaries, maintaining layout, tables, page numbers, and formatting.
5. **OCR Engine**: Performs PaddleOCR extraction on scanned PDFs and image inputs while bypassing OCR for native searchable PDFs.
6. **NER Extractor**: Extracts `PERSON`, `LOCATION`, `ORGANIZATION`, `DATE`, `TIME`, `EMAIL`, `PHONE`, `PASSPORT`, `GOVERNMENT ID`, `MILITARY UNIT`.
7. **AI Insights Engine**: Generates automated domain alerts (e.g., military document detected, historical inscription detected, festival names detected).
