@echo off
echo Restarting client...
echo.

REM Switch to client directory
cd /d "%~dp0client"

REM Kill existing Node.js processes
echo Stopping existing client processes...

REM Start client dev server
echo Starting client dev server...
npm run dev

pause