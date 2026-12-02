# SentinelTranslate AI — Architecture & Processing Diagrams

## 1. System Architecture Diagram

```mermaid
graph TD
    User[Client Application / Frontend UI] -->|HTTP / POST /upload| API[FastAPI Web Server]
    
    subgraph Core AI Model Manager
        MM[ModelManager Singleton]
    end

    subgraph 14-Model Pipeline Layer
        M1[Model 1: Document Analyzer]
        M2[Model 2: PaddleOCR PP-OCRv5 & Preprocessor]
        M3[Model 3: FastText Language Detector & Script Fallback]
        M4[Model 4: SQLite Translation Memory Cache]
        M5[Model 5: Domain Vocabulary Engine]
        M6[Model 6: Neural Translation - IndicTrans2 / NLLB-200]
        M7[Model 7: OCR Error Correction Engine]
        M8[Model 8: Custom Vocabulary & Entity Preserver]
        M9[Model 9: Cultural Context Intelligence Engine]
        M10[Model 10: SpaCy & Regex Named Entity Recognition]
        M11[Model 11: Document Category Classifier]
        M12[Model 12: Quality Estimator & Trust Score]
        M13[Model 13: Security AI - Null-byte Temp Overwriter]
        M14[Model 14: Resource & CPU Performance Monitor]
    end

    API --> M1
    M1 -->|Scan & Type| M2
    M2 -->|Clean Text| M7
    M7 -->|Normalized Text| M11
    M11 -->|Category| M3
    M3 -->|FLORES Code| M4
    M4 -->|Cache Miss| M5
    M5 -->|Term Injection| M6
    M6 -->|Translated English| M8
    M8 -->|Preserved Terms| M9
    M9 -->|Cultural Notes| M10
    M10 -->|Entities| M12
    M12 -->|JSON Output| API
    API -->|Audit Log| AuditDB[(SQLite Audit Database)]
    M13 -->|Auto-Wipe Temp| Disks[(Local Storage)]
```

---

## 2. Pipeline Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant API as FastAPI Router
    participant DA as Document Analyzer
    participant OCR as PaddleOCR Engine
    participant EC as OCR Error Corrector
    participant DC as Document Classifier
    participant LID as Language Detector
    participant TM as Translation Memory
    participant VM as Vocabulary Manager
    participant NMT as IndicTrans2 / NLLB
    participant CC as Cultural Engine
    participant NER as SpaCy NER Extractor
    participant QE as Quality Estimator
    participant SEC as Security AI

    Client->>API: POST /api/v1/translate (Document File)
    API->>DA: analyze_document(file)
    DA-->>API: document_type, should_ocr, extracted_text

    alt Needs OCR (Image / Scanned PDF)
        API->>OCR: ocr_image() / ocr_pdf_pages()
        OCR-->>API: raw_ocr_text, bboxes, confidence
        API->>EC: correct(raw_ocr_text)
        EC-->>API: cleaned_ocr_text
    else Direct Text (Searchable PDF / TXT / DOCX)
        API->>DA: use extracted_text
    end

    API->>DC: classify(text)
    DC-->>API: category, confidence

    API->>LID: detect(text)
    LID-->>API: language, flores_code, confidence

    API->>TM: get(flores_code, text)
    alt Translation Memory Hit
        TM-->>API: cached_translation
    else Memory Miss
        API->>VM: apply_vocabulary(text, source_lang)
        VM-->>API: term_injected_text, applied_terms
        API->>NMT: translate(term_injected_text)
        NMT-->>API: translated_text
        API->>TM: put(flores_code, text, translated_text)
    end

    API->>CC: get_cultural_notes(text, source_lang)
    CC-->>API: cultural_explanations

    API->>NER: extract(translated_text)
    NER-->>API: structured_entities (PERSON, LOCATION, ORG, DATE, ID)

    API->>QE: compute_trust_score(ocr_quality, lang_conf, trans_quality)
    QE-->>API: trust_score (0-100%)

    API->>SEC: secure_delete(temp_image_file)
    SEC-->>API: wiped & unlinked

    API-->>Client: Unified AI JSON Response Payload
```

---

## 3. Processing Flowchart Diagram

```mermaid
flowchart TD
    Start([Upload Document]) --> TypeCheck{Document Type?}
    
    TypeCheck -->|Searchable PDF / TXT / DOCX| ExtractDirect[Direct Text Extraction]
    TypeCheck -->|Image / Scanned PDF| Preprocess[Image Preprocessing: CLAHE, Deskew, Threshold]
    
    Preprocess --> RunOCR[PaddleOCR PP-OCRv5 Inference]
    RunOCR --> ErrorCorrect[OCR Error Correction: Devanagari/Sinhala Fixes]
    
    ExtractDirect --> ClassifyDoc[Document Classification]
    ErrorCorrect --> ClassifyDoc
    
    ClassifyDoc --> DetectLang[FastText Language Detection & Script Fallback]
    
    DetectLang --> CheckTM{Translation Memory Hit?}
    
    CheckTM -->|Yes| FetchCache[Fetch Cached Translation]
    CheckTM -->|No| ApplyVocab[Apply Domain & Custom Vocabulary Injection]
    
    ApplyVocab --> RouteNMT{Source Language?}
    RouteNMT -->|Nepali| IndicTrans[IndicTrans2 NMT Model]
    RouteNMT -->|Sinhala| NLLB[NLLB-200 NMT Model]
    
    IndicTrans --> SaveTM[Store Result in Translation Memory]
    NLLB --> SaveTM
    
    FetchCache --> ExtractNER[SpaCy & Regex NER Extraction]
    SaveTM --> ExtractNER
    
    ExtractNER --> ExtractCultural[Extract Cultural Context Notes]
    ExtractCultural --> ScoreQuality[Calculate Multi-Factor Trust Score 0-100%]
    ScoreQuality --> WipeTemp[Security AI: Overwrite & Delete Temp Files]
    WipeTemp --> End([Return Final AI JSON Output])
```
