@echo off
echo ===================================================
echo           Starting Edu-BOT Servers
echo ===================================================
echo.

echo Starting FastAPI Backend on port 8000...
start "Edu-BOT Backend (FastAPI)" cmd /k "cd /d "%~dp0backend" && venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000"

echo Starting Next.js Frontend on port 3000...
start "Edu-BOT Frontend (Next.js)" cmd /k "cd /d "%~dp0" && npm run dev"

echo.
echo ===================================================
echo Both servers are launching in separate windows!
echo   - Frontend: http://localhost:3000
echo   - Backend:  http://localhost:8000 (Docs: /docs)
echo ===================================================
echo.

