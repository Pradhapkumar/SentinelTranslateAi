#!/usr/bin/env bash
set -e

echo "=========================================================="
echo "  SentinelTranslate AI — macOS Offline Launcher"
echo "=========================================================="
echo ""
echo "[*] Initializing Python FastAPI Backend..."
cd "$(dirname "$0")/backend"
python3 main.py &
PID=$!

echo "[*] Platform active on http://localhost:8000"
echo "[*] Opening Swagger UI: http://localhost:8000/docs"
open http://localhost:8000/docs || true

wait $PID
