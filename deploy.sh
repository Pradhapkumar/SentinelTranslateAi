#!/usr/bin/env bash
# SentinelTranslate AI — Automated Linux Deployment Script
set -e

echo "=========================================================="
echo "  SentinelTranslate AI — Defense-Grade Offline Deployment"
echo "=========================================================="

if ! command -v docker &> /dev/null; then
    echo "[!] Docker not found. Falling back to local python backend..."
    cd backend
    python main.py
    exit 0
fi

echo "[+] Launching Docker containers..."
docker-compose up --build -d

echo "[+] Service status:"
docker-compose ps

echo "=========================================================="
echo "  Deployment Complete ✓"
echo "  Backend API:  http://localhost:8000/api/v1"
echo "  Swagger UI:   http://localhost:8000/docs"
echo "=========================================================="
