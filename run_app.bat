@echo off
title SentinelTranslate AI — Launcher
cls
echo ==========================================================
echo   SentinelTranslate AI — Defense-Grade Offline Platform
echo ==========================================================
echo.
echo [*] Launching Python FastAPI Backend Server...
cd /d "%~dp0backend"
start /B python main.py

echo [*] Waiting 5 seconds for AI models to initialize...
timeout /t 5 /nobreak >nul

echo [*] Opening SentinelTranslate AI Dashboard in Web Browser...
start http://localhost:8000/docs
start http://localhost:5173

echo.
echo [✓] Platform running on http://localhost:8000
echo [*] Press Ctrl+C in terminal window to exit.
echo ==========================================================
