@echo off
echo ============================================
echo  Business Contract AI - Backend Startup
echo ============================================
cd /d "c:\Users\HP\business contract with ai scanning\contract-ai\backend"
echo.
echo [1/2] Ensuring dependencies are installed...
"c:\Users\HP\business contract with ai scanning\.venv\Scripts\pip.exe" install python-multipart --quiet
echo.
echo [2/2] Starting FastAPI server on port 8000...
"c:\Users\HP\business contract with ai scanning\.venv\Scripts\python.exe" -m uvicorn main:app --reload --port 8000
pause
