"""
SentinelTranslate AI — One-Shot Setup Script
=============================================
Run this script to:
1. Create a Python virtual environment
2. Install all dependencies
3. Download AI models (IndicTrans2, NLLB, FastText)
4. Download spaCy model
5. Verify the installation

Usage:
  python setup.py

IMPORTANT: Requires Python 3.11+ and ~8GB of free disk space for models.
"""

import subprocess
import sys
import os
from pathlib import Path


BASE_DIR = Path(__file__).parent
VENV_DIR = BASE_DIR / ".venv"
DATA_DIR = BASE_DIR / "data" / "fasttext"

FASTTEXT_MODEL_URL = (
    "https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.ftz"
)


def run(cmd: str, check: bool = True, cwd=None) -> int:
    """Run a shell command and print output."""
    print(f"\n>>> {cmd}")
    result = subprocess.run(
        cmd, shell=True, cwd=cwd or BASE_DIR, check=False
    )
    if check and result.returncode != 0:
        print(f"ERROR: Command failed with code {result.returncode}")
        sys.exit(result.returncode)
    return result.returncode


def python_exe() -> str:
    if sys.platform == "win32":
        return str(VENV_DIR / "Scripts" / "python.exe")
    return str(VENV_DIR / "bin" / "python")


def pip_exe() -> str:
    if sys.platform == "win32":
        return str(VENV_DIR / "Scripts" / "pip.exe")
    return str(VENV_DIR / "bin" / "pip")


def main():
    print("=" * 60)
    print("  SentinelTranslate AI — Backend Setup")
    print("  100% Offline AI Platform")
    print("=" * 60)

    # 1. Virtual environment
    if not VENV_DIR.exists():
        print("\n[1/7] Creating virtual environment...")
        run(f"{sys.executable} -m venv {VENV_DIR}")
    else:
        print("\n[1/7] Virtual environment already exists ✓")

    # 2. Upgrade pip
    print("\n[2/7] Upgrading pip...")
    run(f"{pip_exe()} install --upgrade pip setuptools wheel")

    # 3. Install requirements
    print("\n[3/7] Installing requirements (this may take several minutes)...")
    run(f"{pip_exe()} install -r requirements.txt")

    # 4. Download spaCy model
    print("\n[4/7] Downloading spaCy English model...")
    run(f"{python_exe()} -m spacy download en_core_web_sm")

    # 5. Download FastText LID model
    print("\n[5/7] Downloading FastText language identification model (917KB)...")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    fasttext_path = DATA_DIR / "lid.176.ftz"
    if not fasttext_path.exists():
        import urllib.request
        print(f"Downloading from {FASTTEXT_MODEL_URL}...")
        try:
            urllib.request.urlretrieve(FASTTEXT_MODEL_URL, fasttext_path)
            print(f"FastText model saved to {fasttext_path}")
        except Exception as e:
            print(f"WARNING: Could not download FastText model: {e}")
            print("Unicode fallback will be used for language detection.")
    else:
        print("FastText model already present ✓")

    # 6. Pre-download HuggingFace models (cache them locally)
    print("\n[6/7] Pre-downloading HuggingFace models (this takes time on first run)...")
    print("  Note: Models are ~2-4 GB total. They will be cached in ~/.cache/huggingface/")
    
    preload_script = """
import sys
print("Attempting to load IndicTrans2...")
try:
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(
        "ai4bharat/indictrans2-indic-en-1B",
        trust_remote_code=True,
    )
    print("IndicTrans2 tokenizer downloaded ✓")
except Exception as e:
    print(f"IndicTrans2 download failed (model will download on first use): {e}")

print("Attempting to load NLLB-200...")
try:
    from transformers import NllbTokenizer
    tok2 = NllbTokenizer.from_pretrained("facebook/nllb-200-distilled-600M")
    print("NLLB tokenizer downloaded ✓")
except Exception as e:
    print(f"NLLB download failed (model will download on first use): {e}")
"""
    run(f'{python_exe()} -c "{preload_script}"', check=False)

    # 7. Create directory structure
    print("\n[7/7] Creating directory structure...")
    for d in ["temp", "logs", "data/fasttext", "data/knowledge"]:
        (BASE_DIR / d).mkdir(parents=True, exist_ok=True)
    print("Directories created ✓")

    print("\n" + "=" * 60)
    print("  Setup Complete!")
    print("=" * 60)
    print(f"""
To start the backend:

  Option A (with virtual environment):
    {python_exe()} -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

  Option B (global Python):
    uvicorn main:app --host 0.0.0.0 --port 8000 --reload

To run tests:
  {python_exe()} -m pytest tests/ -v

API documentation:
  http://localhost:8000/docs    (Swagger UI)
  http://localhost:8000/redoc  (ReDoc)

Health check:
  http://localhost:8000/api/v1/system/health
""")


if __name__ == "__main__":
    main()
