# SentinelTranslate AI — Sequence Diagram

## End-to-End Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    actor User as User / Client
    participant API as FastAPI Router (/api/v1/translate)
    participant DocSvc as DocumentService
    participant PDFSvc as PDFService / PaddleOCR
    participant Corrector as OCRErrorCorrector
    participant Detector as LanguageDetector
    participant TermEngine as TermExplanationEngine
    participant Translator as Translator (IndicTrans2 / NLLB)
    participant NER as NERExtractor
    participant Insights as InsightsEngine

    User->>API: POST /api/v1/translate (job_id / text)
    API->>DocSvc: process_document(file_path, doc_type, job_id)
    
    alt PDF / Image Input
        DocSvc->>PDFSvc: process_pdf(file_path) / ocr_image(file_path)
        PDFSvc-->>DocSvc: extracted_text, ocr_result, page_count
    else DOCX / TXT Input
        DocSvc->>DocSvc: Direct text extraction
    end

    DocSvc->>Corrector: correct(extracted_text)
    Corrector-->>DocSvc: cleaned_text

    DocSvc->>Detector: detect(cleaned_text)
    Detector-->>DocSvc: LanguageResult (npi_Deva / sin_Sinh / other)

    alt Language is NOT Nepali or Sinhala
        DocSvc-->>API: Return FullPipelineResponse ("This prototype currently supports only Nepali and Sinhala documents.")
        API-->>User: Friendly message response
    else Language IS Nepali or Sinhala
        DocSvc->>TermEngine: process(cleaned_text, source_lang)
        TermEngine-->>DocSvc: specialized_terms (20 categories), term_explanations

        DocSvc->>Translator: translate(cleaned_text, source_lang)
        Note over Translator: Chunk processing if > 800 words
        Translator-->>DocSvc: TranslationResult (natural English text)

        DocSvc->>NER: extract(translated_text)
        NER-->>DocSvc: NERResult (PERSON, ORG, MILITARY_UNIT, PASSPORT, etc.)

        DocSvc->>Insights: generate_insights(category, entities, risk, trust, specialized_terms)
        Insights-->>DocSvc: insights_list

        DocSvc-->>API: FullPipelineResponse
        API-->>User: Complete Document Intelligence Output Payload
    end
```
