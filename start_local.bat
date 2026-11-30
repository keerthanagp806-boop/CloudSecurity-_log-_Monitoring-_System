@echo off
title CloudSentinel SIEM Local Server
echo ========================================================
echo Starting CloudSentinel SIEM Local Application
echo ========================================================
echo.

start "CloudSentinel Backend (FastAPI)" cmd /k "cd /d %~dp0backend && .\venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000"
start "CloudSentinel Frontend (Vite)" cmd /k "cd /d %~dp0frontend && npm.cmd run dev"

echo.
echo Waiting for servers to initialize...
timeout /t 4 /nobreak >nul

echo Opening browser at http://localhost:5173 ...
start http://localhost:5173

echo.
echo ========================================================
echo Application is running!
echo Frontend UI:       http://localhost:5173
echo Backend API / Docs: http://localhost:8000/docs
echo ========================================================
