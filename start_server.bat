@echo off
REM Weather API Startup Script (Windows Batch)
echo Starting Weather Intelligence API...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

echo Starting server on http://127.0.0.1:8000
echo Press Ctrl+C to stop the server
echo.

REM Start the server
uvicorn main:app --reload

