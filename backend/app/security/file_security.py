"""
File Security Manager — SentinelTranslate AI
=============================================
Section 1 & Section 13: Defense-Grade File Security:
- Filename sanitization & path traversal prevention
- Random temporary filename assignment
- Null-byte secure overwriting prior to unlinking
- Memory buffer cleanup
"""

import os
import re
import uuid
from pathlib import Path
from loguru import logger
from app.core.config import settings


class FileSecurityManager:
    """Handles secure file creation, sanitization, and destruction."""

    @staticmethod
    def sanitize_filename(filename: str) -> str:
        """
        Sanitize filename to prevent path traversal and shell injection.
        Removes slashes, backslashes, null bytes, and non-printable characters.
        """
        if not filename:
            return f"upload_{uuid.uuid4().hex[:8]}.bin"

        # Extract basename only (strip directories)
        clean = Path(filename).name

        # Strip null bytes and control chars
        clean = re.sub(r"[\x00-\x1f\x7f]", "", clean)

        # Replace non-alphanumeric (except dot, dash, underscore)
        clean = re.sub(r"[^\w\.\-]", "_", clean)

        # Prevent hidden files or leading dots
        clean = clean.lstrip(".")

        if not clean:
            return f"upload_{uuid.uuid4().hex[:8]}.bin"

        return clean[:100]  # Max length limit

    @staticmethod
    def generate_secure_temp_path(original_filename: str) -> Path:
        """Generate a random UUID-based temp file path inside TEMP_DIR."""
        sanitized = FileSecurityManager.sanitize_filename(original_filename)
        ext = Path(sanitized).suffix.lower() or ".bin"
        random_name = f"{uuid.uuid4().hex}{ext}"

        settings.TEMP_DIR.mkdir(parents=True, exist_ok=True)
        target_path = (settings.TEMP_DIR / random_name).resolve()

        # Enforce that target path MUST reside inside TEMP_DIR (path traversal protection)
        temp_dir_resolved = settings.TEMP_DIR.resolve()
        if not str(target_path).startswith(str(temp_dir_resolved)):
            raise ValueError("Path traversal attempt detected in temp path generation.")

        return target_path

    @staticmethod
    def secure_delete(file_path: Path) -> bool:
        """
        Securely delete a file by overwriting with null bytes before removal.
        """
        if not file_path.exists():
            return False

        try:
            size = file_path.stat().st_size
            passes = settings.SECURE_OVERWRITE_PASSES

            with open(file_path, "r+b") as fh:
                for _ in range(passes):
                    fh.seek(0)
                    fh.write(b"\x00" * size)
                    fh.flush()
                    os.fsync(fh.fileno())

            file_path.unlink()
            logger.debug(f"Secure delete (null-overwritten): {file_path.name}")
            return True

        except PermissionError:
            try:
                file_path.unlink(missing_ok=True)
                logger.warning(f"Fallback delete (unlinked): {file_path.name}")
                return True
            except Exception as e:
                logger.error(f"Failed to delete {file_path}: {e}")
                return False
        except Exception as e:
            logger.error(f"Secure delete error for {file_path}: {e}")
            try:
                file_path.unlink(missing_ok=True)
            except Exception:
                pass
            return False

    @staticmethod
    def cleanup_temp_dir() -> int:
        """Wipe all temporary files securely."""
        count = 0
        temp_dir = settings.TEMP_DIR
        if not temp_dir.exists():
            return 0

        for file_path in temp_dir.iterdir():
            if file_path.is_file():
                if FileSecurityManager.secure_delete(file_path):
                    count += 1

        logger.debug(f"Temp cleanup: {count} files wiped")
        return count
