# SentinelTranslate AI — Automated PowerShell Deployment Script
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "  SentinelTranslate AI — Defense-Grade Offline Deployment" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan

# Check Docker
If (-not (Get-Command "docker" -ErrorAction SilentlyContinue)) {
    Write-Host "[!] Docker is not installed or not in PATH." -ForegroundColor Red
    Write-Host "[*] Falling back to local python execution..." -ForegroundColor Yellow
    Set-Location "$PSScriptRoot\backend"
    python main.py
    Exit
}

Write-Host "[+] Building Docker Image and starting services..." -ForegroundColor Green
docker-compose up --build -d

Write-Host "[+] Waiting for healthcheck..." -ForegroundColor Yellow
Start-Sleep -Seconds 10
docker-compose ps

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "  Deployment Complete ✓" -ForegroundColor Green
Write-Host "  Backend API:  http://localhost:8000/api/v1" -ForegroundColor Green
Write-Host "  Swagger UI:   http://localhost:8000/docs" -ForegroundColor Green
Write-Host "==========================================================" -ForegroundColor Cyan
