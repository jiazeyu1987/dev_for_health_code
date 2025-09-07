@echo off
echo Restarting server...
echo.

REM Switch to server directory
cd /d "%~dp0server"

REM Kill existing Python processes
echo Stopping existing server processes...
taskkill /F /IM python.exe 2>nul
timeout /t 2 /nobreak >nul

REM Start server
echo Starting server...
python run.py

pause