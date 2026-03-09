@echo off
title Animake Studios - Web Server
color 0A
echo ========================================
echo   Animake Studios - Website Server
echo ========================================
echo.
echo Starting web server on port 3000...
echo.
echo Website will be available at:
echo   http://localhost:3000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.
cd /d "%~dp0"
start http://localhost:3000
python -m http.server 3000
pause
