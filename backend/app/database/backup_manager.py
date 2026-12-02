"""
Database Backup & Restore Manager — SentinelTranslate AI
==========================================================
Provides atomic SQLite database backups, restores, integrity checks, and validation.
"""

import shutil
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Dict, Any, Optional
from app.core.config import settings
from loguru import logger


class DatabaseBackupManager:
    """Manages SQLite backup, restore, and integrity verification operations."""

    @staticmethod
    def get_backup_dir() -> Path:
        """Get or create backups directory."""
        backup_dir = settings.DATA_DIR / "backups"
        backup_dir.mkdir(parents=True, exist_ok=True)
        return backup_dir

    @staticmethod
    def create_backup() -> Dict[str, Any]:
        """Create a timestamped SQLite database backup file."""
        db_path = settings.DATA_DIR / "sentinel.db"
        if not db_path.exists():
            db_path.parent.mkdir(parents=True, exist_ok=True)
            # Create empty sqlite db file if missing
            con = sqlite3.connect(str(db_path))
            con.close()

        backup_dir = DatabaseBackupManager.get_backup_dir()
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        backup_file = backup_dir / f"sentinel_backup_{timestamp}.db"

        # Safe online backup using SQLite backup API
        try:
            con_src = sqlite3.connect(str(db_path))
            con_dst = sqlite3.connect(str(backup_file))
            with con_dst:
                con_src.backup(con_dst)
            con_dst.close()
            con_src.close()

            logger.info(f"Database backup created: {backup_file.name}")
            return {
                "status": "success",
                "filename": backup_file.name,
                "path": str(backup_file.resolve()),
                "size_bytes": backup_file.stat().st_size,
                "timestamp": timestamp,
            }
        except Exception as e:
            logger.error(f"Backup creation failed: {e}")
            raise e

    @staticmethod
    def verify_backup(backup_path: Path) -> bool:
        """Verify SQLite database integrity using PRAGMA quick_check."""
        if not backup_path.exists():
            return False

        try:
            con = sqlite3.connect(str(backup_path))
            cursor = con.cursor()
            cursor.execute("PRAGMA quick_check;")
            res = cursor.fetchone()
            con.close()
            return res and res[0] == "ok"
        except Exception as e:
            logger.error(f"Backup verification error for {backup_path}: {e}")
            return False

    @staticmethod
    def list_backups() -> List[Dict[str, Any]]:
        """List all available SQLite backup files."""
        backup_dir = DatabaseBackupManager.get_backup_dir()
        backups = []
        for file in backup_dir.glob("*.db"):
            is_valid = DatabaseBackupManager.verify_backup(file)
            backups.append({
                "filename": file.name,
                "path": str(file.resolve()),
                "size_bytes": file.stat().st_size,
                "created_at": datetime.fromtimestamp(file.stat().st_mtime, tz=timezone.utc).isoformat(),
                "verified": is_valid,
            })

        return sorted(backups, key=lambda x: x["created_at"], reverse=True)

    @staticmethod
    def restore_backup(backup_filename: str) -> bool:
        """Restore database from an existing verified backup file."""
        backup_dir = DatabaseBackupManager.get_backup_dir()
        backup_path = backup_dir / backup_filename

        if not backup_path.exists():
            raise FileNotFoundError(f"Backup file '{backup_filename}' not found.")

        if not DatabaseBackupManager.verify_backup(backup_path):
            raise ValueError(f"Backup file '{backup_filename}' failed integrity verification.")

        target_db = settings.DATA_DIR / "sentinel.db"
        shutil.copy2(backup_path, target_db)
        logger.info(f"Database restored from backup: {backup_filename}")
        return True
