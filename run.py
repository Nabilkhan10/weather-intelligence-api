"""
Simple script to run the Weather Intelligence API server.
Just run: python run.py or py run.py
"""

import uvicorn
import sys
import os

# Add current directory to path to ensure imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("🌤  Starting Weather Intelligence API...")
    print("📡  Server will be available at: http://127.0.0.1:8000")
    print("📚  API Docs: http://127.0.0.1:8000/docs")
    print("🛑  Press Ctrl+C to stop the server\n")

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, log_level="info")
