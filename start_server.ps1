# Weather API Startup Script
# This script activates the virtual environment and starts the FastAPI server

Write-Host "Starting Weather Intelligence API..." -ForegroundColor Green
Write-Host ""

# Activate virtual environment
if (Test-Path "venv\Scripts\Activate.ps1") {
    & "venv\Scripts\Activate.ps1"
    Write-Host "Virtual environment activated" -ForegroundColor Cyan
} else {
    Write-Host "Error: Virtual environment not found. Run: python -m venv venv" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Starting server on http://127.0.0.1:8000" -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start the server
uvicorn main:app --reload

