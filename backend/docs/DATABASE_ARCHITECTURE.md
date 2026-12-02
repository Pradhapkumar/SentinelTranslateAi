# Enterprise Database Architecture — SentinelTranslate AI

## 1. Overview & ER Diagram

**SentinelTranslate AI** uses a normalized SQLite relational architecture with SQLAlchemy ORM. It is fully ready for future seamless migration to PostgreSQL without any application code changes.

```
┌─────────────────┐       1:N       ┌─────────────────┐
│    documents    ├─────────────────┤   ocr_results   │
└────────┬────────┘                 └─────────────────┘
         │
         │                1:N       ┌─────────────────┐
         ├──────────────────────────┤   translations  │
         │                          └─────────────────┘
         │
         │                1:N       ┌─────────────────┐
         ├──────────────────────────┤    summaries    │
         │                          └─────────────────┘
         │
         │                1:N       ┌─────────────────┐
         ├──────────────────────────┤    keywords     │
         │                          └─────────────────┘
         │
         │                1:N       ┌─────────────────┐
         ├──────────────────────────┤    entities     │
         │                          └─────────────────┘
         │
         │                1:N       ┌─────────────────┐
         ├──────────────────────────┤  risk_analysis  │
         │                          └─────────────────┘
         │
         │                1:N       ┌─────────────────┐
         └──────────────────────────┤    insights     │
                                    └─────────────────┘
```

---

## 2. Table Specifications

1. **`documents`**: Base document metadata (`id`, `filename`, `document_type`, `language`, `page_count`, `file_size`, `processing_time`, `created_at`).
2. **`ocr_results`**: Page-level OCR outputs (`id`, `document_id`, `page_number`, `ocr_text`, `ocr_quality`, `bounding_boxes`, `processing_time`).
3. **`translations`**: Translation execution records (`id`, `document_id`, `source_language`, `target_language`, `translated_text`, `translation_model`, `translation_quality`, `cache_hit`).
4. **`summaries`**: Executive summaries (`id`, `document_id`, `short_summary`, `detailed_summary`, `key_points`).
5. **`keywords`**: Categorized document keywords (`id`, `document_id`, `keyword`, `category`, `confidence`).
6. **`entities`**: Extracted NER entities (`id`, `document_id`, `entity`, `entity_type`, `confidence`).
7. **`risk_analysis`**: Threat classifications (`id`, `document_id`, `risk_level`, `reason`, `flagged_terms`).
8. **`insights`**: AI intelligence insight statements (`id`, `document_id`, `title`, `description`, `severity`).
9. **`audit_logs`**: Operational audit events (`id`, `timestamp`, `action`, `username`, `processing_time`, `status`).
10. **`system_metrics`**: System health performance logs (`id`, `timestamp`, `cpu`, `ram`, `disk`, `cache_usage`, `processing_speed`).

---

## 3. Database Backup & Restore API

- **Trigger Backup**: `POST /api/v1/system/backup`
- **Check DB Health**: `GET /api/v1/system/db-health`
