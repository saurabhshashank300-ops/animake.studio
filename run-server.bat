@echo off
title Animake Studios - Full Server (Backend + Frontend)
color 0A
echo ========================================
echo   Animake Studios - Full Server
echo ========================================
echo.
echo Starting backend server (Flask)...
echo Backend API: http://localhost:3000
echo.
echo Starting frontend server...
echo Website: http://localhost:3000
echo Admin: http://localhost:3000/admin.html
echo.
echo Press Ctrl+C to stop both servers
echo ========================================
echo.
cd /d "%~dp0"

REM Check if Flask is installed
python -c "import flask" 2>nul
if errorlevel 1 (
    echo Installing required packages...
    pip install -r requirements.txt
    echo.
)

REM Start Flask server (runs on port 3000 and serves static files)
start http://localhost:3000
python server.py

pause
