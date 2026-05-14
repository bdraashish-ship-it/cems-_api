@echo off
echo Starting CEMS FastAPI Server...
.\venv\Scripts\python -m uvicorn app.main:app --reload
pause
