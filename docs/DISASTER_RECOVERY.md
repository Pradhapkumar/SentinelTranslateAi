# Disaster Recovery & Restoration Guide — SentinelTranslate AI

## 1. Disaster Recovery Procedures

In the event of hardware failure, disk corruption, or emergency migration:

### Step 1: Database Restoration
1. Identify the latest verified backup file in `data/backups/sentinel_backup_YYYYMMDD_HHMMSS.db`.
2. Stop the backend service:
   ```bash
   docker-compose down
   ```
3. Restore database file using python backup tool:
   ```python
   from app.database.backup_manager import DatabaseBackupManager
   DatabaseBackupManager.restore_backup("sentinel_backup_YYYYMMDD_HHMMSS.db")
   ```
4. Verify database integrity:
   ```python
   DatabaseBackupManager.verify_backup("data/sentinel.db")
   ```

### Step 2: Model Weight Cache Recovery
1. Ensure model cache volume (`model_cache`) is present.
2. Re-mount local model files (`ai4bharat/indictrans2-indic-en-1B`, `facebook/nllb-200-distilled-600M`, `fasttext/lid.176.ftz`).

### Step 3: Service Health Verification
1. Restart application stack:
   ```bash
   docker-compose up -d
   ```
2. Confirm health check:
   ```bash
   curl http://localhost:8000/api/v1/system/health
   ```
