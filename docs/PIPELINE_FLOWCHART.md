# SentinelTranslate AI — Pipeline Flowchart

## End-to-End Processing Workflow

```mermaid
flowchart TD
    A[Upload File: PDF / Image / DOCX / TXT] --> B[Identify Document Format]
    
    B -->|Searchable PDF| C[Extract Text via PyMuPDF]
    B -->|Scanned PDF / Image| D[PaddleOCR Extraction]
    B -->|DOCX / TXT| E[Direct Text Read]
    
    C --> F[OCR Error Correction: Repair Unicode & Hyphenation]
    D --> F
    E --> F
    
    F --> G{Language Detection: FastText & Unicode}
    
    G -->|Nepali / Sinhala| H[Term Explanation Engine & Vocabulary Matching]
    G -->|Other Language| Z[Return: Prototype supports only Nepali & Sinhala]
    
    H --> I{Word Count Check}
    I -->|<= 800 words| J[Direct Neural Translation]
    I -->|> 800 words| K[Split into 500-800 Word Paragraph Chunks]
    
    K --> L[Translate Chunks sequentially/batch]
    L --> M[Merge Chunks & Restore Page Numbering / Structure]
    J --> M
    
    M --> N[Extract Named Entities: spaCy + Regex]
    N --> O[Generate AI Insights & Compute Quality/Trust Scores]
    O --> P[Return Complete Document Intelligence Output]
```
