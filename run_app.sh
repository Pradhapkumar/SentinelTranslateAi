#!/usr/bin/env bash
set -e

echo "=========================================================="
echo "  SentinelTranslate AI — Defense-Grade Offline Platform"
echo "=========================================================="
echo ""
echo "[*] Launching Python FastAPI Backend Server..."
cd "$(dirname "$0")/backend"
python main.py &
BACKEND_PID=$!

echo "[*] Platform active on http://localhost:8000"
echo "[*] Swagger Documentation: http://localhost:8000/docs"
wait $BACKEND_PID
